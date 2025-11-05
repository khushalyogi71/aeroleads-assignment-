require 'csv'

class CallsController < ApplicationController
  before_action :set_call, only: [:show, :cancel]
  
  def index
    @calls = Call.recent.limit(100)
    @calls = @calls.by_status(params[:status]) if params[:status].present?
    
    @stats = {
      total: Call.count,
      pending: Call.pending.count,
      initiated: Call.initiated.count,
      completed: Call.completed.count,
      failed: Call.failed.count,
      answered: Call.answered.count
    }
  end
  
  def show
  end
  
  def new
    @call = Call.new
  end
  
  def create
    phone_number = params[:phone_number]&.strip
    
    if phone_number.blank?
      redirect_to new_call_path, alert: "Phone number is required"
      return
    end
    
    call = Call.create!(phone_number: phone_number, status: 'pending')
    CallJob.perform_later(call.id)
    
    redirect_to calls_path, notice: "Call queued for #{phone_number}"
  end
  
  def upload
    if params[:file].present?
      process_csv_upload(params[:file])
    elsif params[:numbers].present?
      process_text_upload(params[:numbers])
    else
      redirect_to new_call_path, alert: "Please provide a file or paste phone numbers"
      return
    end
    
    redirect_to calls_path, notice: "Calls queued successfully"
  end
  
  def cancel
    @call.update(status: 'canceled', result: 'Canceled by user')
    redirect_to calls_path, notice: "Call canceled"
  end
  
  def ai_prompt
    prompt = params[:prompt]&.strip
    
    if prompt.blank?
      render json: { error: "Prompt is required" }, status: :bad_request
      return
    end
    
    # Extract phone number from prompt using regex
    phone_number = extract_phone_from_prompt(prompt)
    
    if phone_number.blank?
      render json: { error: "Could not extract phone number from prompt" }, status: :bad_request
      return
    end
    
    call = Call.create!(phone_number: phone_number, status: 'pending')
    CallJob.perform_later(call.id)
    
    render json: { 
      success: true, 
      message: "Call queued for #{phone_number}",
      call_id: call.id,
      phone_number: phone_number
    }
  end
  
  private
  
  def set_call
    @call = Call.find(params[:id])
  end
  
  def process_csv_upload(file)
    CSV.foreach(file.path, headers: true) do |row|
      phone = row['phone_number'] || row['phone'] || row['number'] || row[0]
      next if phone.blank?
      
      call = Call.create!(phone_number: phone.strip, status: 'pending')
      CallJob.perform_later(call.id)
    end
  rescue => e
    Rails.logger.error "CSV upload error: #{e.message}"
    redirect_to new_call_path, alert: "Error processing CSV: #{e.message}"
  end
  
  def process_text_upload(text)
    numbers = text.split(/[\n,;]+/).map(&:strip).reject(&:blank?)
    
    numbers.each do |number|
      call = Call.create!(phone_number: number, status: 'pending')
      CallJob.perform_later(call.id)
    end
  end
  
  def extract_phone_from_prompt(prompt)
    # Try to find phone numbers in various formats
    patterns = [
      /\+\d{10,15}/,                    # +12345678901
      /\d{3}[\s\-]?\d{3}[\s\-]?\d{4}/, # 123-456-7890 or 123 456 7890
      /1[\s\-]?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{4}/, # 1-234-567-8900
      /\d{10}/                          # 1234567890
    ]
    
    patterns.each do |pattern|
      match = prompt.match(pattern)
      return match[0] if match
    end
    
    nil
  end
end
