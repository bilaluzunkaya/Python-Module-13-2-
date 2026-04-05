from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)


def get_db_connection():
  return mysql.connector.connect(
    host="localhost",
    user="root",
    password="samsunlu",
    database="flight_game"
  )


@app.route('/airport/<string:icao>', methods=['GET'])
def get_airport(icao):
  connection = get_db_connection()
  cursor = connection.cursor(dictionary=True)

  query = "SELECT ident as ICAO, name as Name, municipality as Location FROM airport WHERE ident = %s"
  cursor.execute(query, (icao,))
  result = cursor.fetchone()

  cursor.close()
  connection.close()

  if result:
    return jsonify(result)
  else:
    return jsonify({"error": "Airport not found"}), 404


if __name__ == '__main__':
  app.run(port=5001)
