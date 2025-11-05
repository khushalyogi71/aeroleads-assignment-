Rails.application.routes.draw do
  root 'calls#index'
  
  resources :calls, only: [:index, :show, :new, :create] do
    member do
      patch :cancel
    end
    collection do
      post :upload
      post :ai_prompt
    end
  end
  
  # Twilio webhooks
  post '/twilio/voice', to: 'twilio#voice'
  post '/twilio/status', to: 'twilio#status'
end
