require 'twilio-ruby'

class CallJob < ApplicationJob
  queue_as :default
  
  def perform(call_id)
    call = Call.find(call_id)
    
    return if call.completed? || call.canceled?
    
    begin
      # Get Twilio credentials from environment
      account_sid = ENV['TWILIO_ACCOUNT_SID']
      auth_token = ENV['TWILIO_AUTH_TOKEN']
      from_number = ENV['TWILIO_FROM_NUMBER']
      webhook_url = ENV['TWILIO_WEBHOOK_URL'] || "https://your-domain.com/twilio/status"
      
      unless account_sid && auth_token && from_number
        call.update(status: 'failed', result: 'Missing Twilio credentials')
        return
      end
      
      client = Twilio::REST::Client.new(account_sid, auth_token)
      
      # Normalize phone number
      phone_number = normalize_phone(call.phone_number)
      
      # Create the call
      twilio_call = client.calls.create(
        to: phone_number,
        from: from_number,
        url: webhook_url, # TwiML URL for call instructions
        status_callback: "#{ENV['TWILIO_STATUS_CALLBACK_URL'] || webhook_url}/status",
        status_callback_event: ['initiated', 'ringing', 'answered', 'completed'],
        method: 'POST'
      )
      
      call.update(
        twilio_sid: twilio_call.sid,
        status: 'initiated',
        result: "Call initiated: #{twilio_call.sid}"
      )
      
      Rails.logger.info "Call initiated: #{call.id} -> #{phone_number} (Twilio SID: #{twilio_call.sid})"
      
    rescue Twilio::REST::RestError => e
      error_message = "Twilio error: #{e.message}"
      call.update(status: 'failed', result: error_message)
      Rails.logger.error "Call failed: #{call.id} - #{error_message}"
      
    rescue => e
      error_message = "Unexpected error: #{e.message}"
      call.update(status: 'failed', result: error_message)
      Rails.logger.error "Call failed: #{call.id} - #{error_message}"
    end
  end
  
  private
  
  def normalize_phone(phone)
    # Remove all non-digit characters except +
    cleaned = phone.gsub(/[^\d+]/, '')
    
    # If it doesn't start with +, assume US number and add +1
    if cleaned.start_with?('+')
      cleaned
    elsif cleaned.length == 10
      "+1#{cleaned}"
    elsif cleaned.length == 11 && cleaned.start_with?('1')
      "+#{cleaned}"
    else
      phone # Return original if we can't normalize
    end
  end
end
