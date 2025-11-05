class Call < ApplicationRecord
  validates :phone_number, presence: true, format: { with: /\A\+?[\d\s\-\(\)]+\z/, message: "must be a valid phone number" }
  
  enum status: {
    pending: 'pending',
    initiated: 'initiated',
    ringing: 'ringing',
    answered: 'answered',
    completed: 'completed',
    busy: 'busy',
    failed: 'failed',
    no_answer: 'no_answer',
    canceled: 'canceled'
  }
  
  scope :recent, -> { order(created_at: :desc) }
  scope :by_status, ->(status) { where(status: status) }
  
  def update_from_twilio(twilio_call)
    update(
      status: map_twilio_status(twilio_call.status),
      result: twilio_call.status,
      duration: twilio_call.duration,
      started_at: twilio_call.start_time,
      ended_at: twilio_call.end_time
    )
  end
  
  private
  
  def map_twilio_status(twilio_status)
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
      twilio_status&.downcase&.gsub('-', '_')
    else
      'failed'
    end
  end
end
