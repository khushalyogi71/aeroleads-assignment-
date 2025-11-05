require 'twilio-ruby'

class TwilioController < ApplicationController
  skip_before_action :verify_authenticity_token, only: [:voice, :status]
  
  # TwiML endpoint for call instructions
  def voice
    call_sid = params[:CallSid]
    
    # You can customize this TwiML based on call requirements
    response = Twilio::TwiML::VoiceResponse.new do |r|
      r.say(message: "Hello, this is an automated call from the autodialer system.", voice: 'alice')
      r.say(message: "How can I help you today?", voice: 'alice')
      r.pause(length: 5)
      r.say(message: "Thank you for your time. Goodbye.", voice: 'alice')
      r.hangup
    end
    
    render xml: response.to_s, content_type: 'text/xml'
  end
  
  # Status callback endpoint
  def status
    call_sid = params[:CallSid]
    call_status = params[:CallStatus]
    call_duration = params[:CallDuration]
    
    call = Call.find_by(twilio_sid: call_sid)
    
    if call
      call.update(
        status: map_status(call_status),
        result: "Status: #{call_status}",
        duration: call_duration&.to_i
      )
      
      Rails.logger.info "Call status updated: #{call_sid} -> #{call_status}"
    else
      Rails.logger.warn "Call not found for Twilio SID: #{call_sid}"
    end
    
    head :ok
  end
  
  private
  
  def map_status(twilio_status)
    case twilio_status&.downcase
    when 'queued', 'initiated', 'initiating'
      'initiated'
    when 'ringing'
      'ringing'
    when 'in-progress', 'answered'
      'answered'
    when 'completed'
      'completed'
    when 'busy'
      'busy'
    when 'failed', 'canceled', 'no-answer'
      twilio_status.downcase.gsub('-', '_')
    else
      'failed'
    end
  end
end
