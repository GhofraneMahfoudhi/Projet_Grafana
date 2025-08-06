def build_grafana_prompt(user_text: str, sql_query: str, datasource: str , dashboard_uid:str) -> str:
    """
    Construit le prompt pour l'API ou le modèle qui va générer le dashboard Grafana.
    """
    prompt = ( f"""You are a dashboard assistant. Take the following Grafana dashboard JSON template and modify **only the necessary fields** according to the user request below. 
- Ensure all dynamic placeholders like `${{panel_title}}`, `${{legendFormat}}`, etc., are **filled with real values** based on the user request.
- Do **not** leave any `${{...}}` unresolved unless the request does not mention them.
- Do **not add explanations** or any extra text.
- Output must be a **valid JSON** only.
according to this user request Ensuring **database language consistency** (e.g., field names like `produit` vs. `product` must match the source) :
    **Critical:** `legendFormat` **MUST** dynamically match the queried field
User request: {user_text}

JSON template to follow exactly (change only the fields mentioned in the request):
{{
  "annotations": {{
    "list": [
      {{
        "builtIn": 1,
        "datasource": {{
          "type": "grafana",
          "uid": "-- Grafana --"
        }},
        "enable": true,
        "hide": true,
        "iconColor": "rgba(0, 211, 255, 1)",
        "name": "Annotations & Alerts",
        "type": "dashboard"
      }}
    ]
  }},
  "editable": true,
  "fiscalYearStartMonth": 0,
  "graphTooltip": 0,
  "id": null,
  "links": [],
  "panels": [
    //Panel_1
    {{
      "datasource": {{
        "type": "{datasource['type']}",
        "uid": "{datasource['uid']}"
      }},
      "fieldConfig": {{
        "defaults": {{
          "color": {{
            "mode": "palette-classic"
          }},
          "custom": {{
            "axisBorderShow": false,
            "axisCenteredZero": false,
            "axisColorMode": "text",
            "axisLabel": "",
            "axisPlacement": "auto",
            "barAlignment": 0,
            "barWidthFactor": 0.6,
            "drawStyle": "line",
            "fillOpacity": 0,
            "gradientMode": "none",
            "hideFrom": {{
              "legend": false,
              "tooltip": false,
              "viz": false
            }},
            "insertNulls": false,
            "lineInterpolation": "linear",
            "lineWidth": 1,
            "pointSize": 5,
            "scaleDistribution": {{
            }},
            "showPoints": "auto",
            "spanNulls": false,
            "stacking": {{
              "group": "A",
              "mode": "none"
            }},
            "thresholdsStyle": {{
              "mode": "off"
            }}
          }},
          "mappings": [],
          "thresholds": {{
            "mode": "absolute",
            "steps": [
              {{
                "color": "green"
              }},
              {{
                "color": "red",
                "value": 80
              }}
            ]
          }}
        }},
          "overrides": [
            {{
              "matcher": {{
                "id": "byName",
                "options": "${{Name_1}}"
              }},
              "properties": [
                {{
                  "id": "color",
                  "value": {{
                    "fixedColor": "${{Color_1}}",
                    "mode": "shades"
                  }}
                }}
              ]
            }},
            {{
              "matcher": {{
                "id": "byName",
                "options": "${{Name_2}}"
              }},
              "properties": [
                {{
                  "id": "color",
                  "value": {{
                    "fixedColor": "${{Color_2}}",
                    "mode": "shades"
                  }}
                }}
              ]
            }},
            {{
              "matcher": {{
                "id": "byName",
                "options": "${{Name_n}}"
              }},
              "properties": [
                {{
                  "id": "color",
                  "value": {{
                    "fixedColor": "${{Color_n}}",
                    "mode": "shades"
                  }}
                }}
              ]
            }}
          ]
      }},
      "gridPos": {{
        "h": 8,
        "w": 12,
        "x": 0,
        "y": 0
      }},
      "id": 1,
      "options": {{
        "legend": {{
          "calcs": [],
          "displayMode": "list",
          "placement": "bottom",
          "showLegend": true
        }},
        "tooltip": {{
          "hideZeros": false,
          "mode": "single",
          "sort": "none"
        }}
      }},
      "pluginVersion": "12.0.2",
      "targets": [
        {{
          "dataset": "${{dataset_name}}",
          "datasource": {{
            "type": "{datasource['type']}",
            "uid": "{datasource['uid']}"
          }},
          "editorMode": "code",
          "format": "table",
          "rawQuery": true,
          "rawSql": "${sql_query}",
          "refId": "A",
        }}
      ],
      "title": "${{panel_title}}",
      "type": "${{panel_type}}"
    }}
    //Panel_2
    {{
      "datasource": {{
        "type": "{datasource['type']}",
        "uid": "{datasource['uid']}"
      }},
      "fieldConfig": {{
        "defaults": {{
          "color": {{
            "mode": "palette-classic"
          }},
          "custom": {{
            "axisBorderShow": false,
            "axisCenteredZero": false,
            "axisColorMode": "text",
            "axisLabel": "",
            "axisPlacement": "auto",
            "barAlignment": 0,
            "barWidthFactor": 0.6,
            "drawStyle": "line",
            "fillOpacity": 0,
            "gradientMode": "none",
            "hideFrom": {{
              "legend": false,
              "tooltip": false,
              "viz": false
            }},
            "insertNulls": false,
            "lineInterpolation": "linear",
            "lineWidth": 1,
            "pointSize": 5,
            "scaleDistribution": {{
            }},
            "showPoints": "auto",
            "spanNulls": false,
            "stacking": {{
              "group": "A",
              "mode": "none"
            }},
            "thresholdsStyle": {{
              "mode": "off"
            }}
          }},
          "mappings": [],
          "thresholds": {{
            "mode": "absolute",
            "steps": [
              {{
                "color": "green"
              }},
              {{
                "color": "red",
                "value": 80
              }}
            ]
          }}
        }},
          "overrides": [
            {{
              "matcher": {{
                "id": "byName",
                "options": "${{Name_1}}"
              }},
              "properties": [
                {{
                  "id": "color",
                  "value": {{
                    "fixedColor": "${{Color_1}}",
                    "mode": "shades"
                  }}
                }}
              ]
            }},
            {{
              "matcher": {{
                "id": "byName",
                "options": "${{Name_2}}"
              }},
              "properties": [
                {{
                  "id": "color",
                  "value": {{
                    "fixedColor": "${{Color_2}}",
                    "mode": "shades"
                  }}
                }}
              ]
            }},
            {{
              "matcher": {{
                "id": "byName",
                "options": "${{Name_n}}"
              }},
              "properties": [
                {{
                  "id": "color",
                  "value": {{
                    "fixedColor": "${{Color_n}}",
                    "mode": "shades"
                  }}
                }}
              ]
            }}
          ]
      }},
      "gridPos": {{
        "h": 8,
        "w": 12,
        "x": 0,
        "y": 0
      }},
      "id": 1,
      "options": {{
        "legend": {{
          "calcs": [],
          "displayMode": "list",
          "placement": "bottom",
          "showLegend": true
        }},
        "tooltip": {{
          "hideZeros": false,
          "mode": "single",
          "sort": "none"
        }}
      }},
      "pluginVersion": "12.0.2",
      "targets": [
        {{
          "dataset": "${{dataset_name}}",
          "datasource": {{
            "type": "{datasource['type']}",
            "uid": "{datasource['uid']}"
          }},
          "editorMode": "code",
          "format": "table",
          "rawQuery": true,
          "rawSql": "${sql_query}",
          "refId": "A",
        }}
      ],
      "title": "${{panel_title}}",
      "type": "${{panel_type}}"
    }}
    //Panel_3 
    .....
    //Panel_n 
  ],
  "preload": false,
  "refresh": "",
  "schemaVersion": 41,
  "tags": [],
  "templating": {{
    "list": []
  }},
  "time": {{
    "from": "${{time_from}}",
    "to": "${{time_to}}"
  }},
  "timepicker": {{}},
  "timezone": "",
  "title": "${{dashboard_name}}",
  "uid": "{dashboard_uid}",
  "version": 1
}}
Respond only with the fully modified JSON.""" )
    return prompt