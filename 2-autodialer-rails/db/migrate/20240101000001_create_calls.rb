class CreateCalls < ActiveRecord::Migration[7.1]
  def change
    create_table :calls do |t|
      t.string :phone_number, null: false
      t.string :status, default: 'pending', null: false
      t.string :twilio_sid
      t.text :result
      t.integer :duration
      t.datetime :started_at
      t.datetime :ended_at
      
      t.timestamps
    end
    
    add_index :calls, :status
    add_index :calls, :twilio_sid
    add_index :calls, :created_at
  end
end
