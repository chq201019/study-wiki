---
title: "深化：模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「模型下线与迁移——面向MQTT/TLS的操作与验收」补充 MQTT 3.1.1/5 over TLS 联网与重连场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d20", "维护与误区", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d20-maintenance-antipatterns/r05-003-model-deprecation.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理

「深化：模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D20-deepen-003）。本页按自动化脚本与批处理组织：验收命令为 `python3 tools/model_eval.py --candidates modelA,modelB --suite…`，通过标准为「截止日期纳入计划」，核验日期 2026-12-16；算例口径种子 538 示例：帧长 66 B、CRC16=0xBDFA、RSSI -83 dBm、退避 8 s、输入约 858 token/输出约 178 token（示例单价折算 USD 0.000471）。

## 事实与参数锚点：深化：模型下线与迁移——面向MQTT…（D20-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D20-deepen-003 |
| 主题焦点 | 自动化脚本与批处理：围绕「模型下线与迁移——面向MQTT/TLS的操作与验收」补充 MQTT 3.1.1/5 over TLS 联网与重连场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D20-deepen-003 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D20-deepen-003 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D20-deepen-003 |
| 主验证命令 | `python3 tools/model_eval.py --candidates modelA,modelB --suite…` · 记录 D20-deepen-003 |
| 验收指标 | 截止日期纳入计划 · 记录 D20-deepen-003 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D20-deepen-003 |

## 故障现象与参数对照：深化：模型下线与迁移——面向MQTT…（D20-deepen-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D20-deepen-003） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 538 示例：帧长 66 B、CRC16=0xBDFA、RSSI -83 dBm、退避 8 s、输入约 858 token/输出约 178 token（示例单价折算 USD 0.000471） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D20-deepen-003 的版本、链接与复查周期 |

## 可核验事实清单（D20-deepen-003）

- **事实 1：** 关注厂商弃用时间表，提前 1–2 个月评估替代模型。（D20-deepen-003）
- **事实 2：** 用领域评测集比较替代模型的质量/延迟/成本，不只看跑分。（D20-deepen-003）
- **事实 3：** 替换后检查提示词/工具调用/结构化输出兼容性。（D20-deepen-003）
- **事实 4：** 文档中模型名/价格/上下文窗口同步更新。（D20-deepen-003）
- **事实 5：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D20-deepen-003）
- **事实 6：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D20-deepen-003）
- **事实 7：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D20-deepen-003）
- **事实 8：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D20-deepen-003）
- **事实 9：** 模型/版本弃用通告后的评估、替换与回归：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D20-deepen-003）
- **事实 10：** 种子 538 示例：帧长 66 B、CRC16=0xBDFA、RSSI -83 dBm、退避 8 s、输入约 858 token/输出约 178 token（示例单价折算 USD 0.000471）（D20-deepen-003）

## 场景拆解与工程边界：深化：模型下线与迁移——面向MQTT…（D20-deepen-003）

「深化：模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理」（D20-deepen-003）不假设读者记住手册细节，先把 MQTT 3.1.1/5 over TLS 联网与重连的寄存器/协议字段与自动化脚本与批处理的观测点放到同一证据目录。（记录 S0538-3216/1） 关键参数包括明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，寄存器/协议字段涉及固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S0538-3216/2）

检查 D20-deepen-003 时不要漏掉：日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00；把它对应到编号 S0538-3216 的命令输出。围绕 D20-deepen-003，关注厂商弃用时间表，提前 1–2 个月评估替代模型。（D20-deepen-003）；该条对应记录编号 S0538-3216（补充：见「深化：模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理」）。对 D20-deepen-003 的验收而言，替换后检查提示词/工具调用/结构化输出兼容性。（D20-deepen-003）；核对通过后登记 S0538-3216。

从风险控制角度，文档中模型名/价格/上下文窗口同步更新。（D20-deepen-003）；在 D20-deepen-003 中把它写成失败注入或回归用例（S0538-3216）。在执行记录中补充：Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D20-deepen-003），并由 D20-deepen-003 的验收清单核对（S0538-3216）。对 D20-deepen-003 的预算口径（S0538-3216）：输入 858 token、输出 178 token、折算 USD 0.000471；伴随 0xBDFA/66 B/-83 dBm/8 s 的复算参数。

团队复用时把本页的检查清单和模板放入 MQTT 3.1.1/5 over TLS 联网与重连的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「深化：模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理」）。（记录 S0538-3216/3） 记录 D20-deepen-003 的下一步：按 `python3 tools/model_eval.py --candidates modelA,modelB --suite…` 复跑并保存输出；若仍失败，把等到下线当天才迁移写成最小反例。（记录 S0538-3216/4）

围绕 D20-deepen-003，MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D20-deepen-003）；该条对应记录编号 S0538-3216（补充：见「深化：模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理」）。从 MQTT 3.1.1/5 over TLS 联网与重连的观测点出发，种子 538 示例：帧长 66 B、CRC16=0xBDFA、RSSI -83 dBm、退避 8 s、输入约 858 token/输出约 178 token（示例单价折算 USD 0.000471）（D20-deepen-003）；D20-deepen-003 的复跑结果记入 S0538-3216。将固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16 列为 D20-deepen-003 的必填证据（编号 S0538-3216）。本页 S0538-3216 复算样例：0xBDFA（CRC16）、66 B 载荷、-83 dBm、8 s、858/178 token、USD 0.000471，记录于 D20-deepen-003。

面向 MQTT 3.1.1/5 over TLS 联网与重连的「深化：模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理」（D20-deepen-003）：先列自动化脚本与批处理的输入/输出与判定阈值，再运行 `python3 tools/model_eval.py --candidates modelA,modelB --suite…` 对照结果。（记录 S0538-3216/5） 本页 S0538-3216 复算样例：0xBDFA（CRC16）、66 B 载荷、-83 dBm、8 s、858/178 token、USD 0.000471，记录于 D20-deepen-003。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 MQTT 3.1.1/5 over TLS 联网与重连故障先读本页清单避免重复踩坑（补充：见「深化：模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理」）。（记录 S0538-3216/6）

检查 D20-deepen-003 时不要漏掉：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志；把它对应到编号 S0538-3216 的命令输出。把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：典型故障现象：TLS 握手失败 -0x7280/cert verify failed，最终以 `python3 tools/model_eval.py --candidates modelA,modelB --suite…` 输出复核（D20-deepen-003 / S0538-3216）（补充：见「深化：模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理」）。在 D20-deepen-003 的核查（编号 S0538-3216）中，日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280。

## 实践要点速览（8 条）（D20-deepen-003）

1. **范围与完成定义。** 处理「深化：模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理」时先固定完成定义：以 `python3 tools/model_eval.py --candidates modelA,modelB --suite…` 复跑并满足「截止日期纳入计划」，改动范围限定在 MQTT 3.1.1/5 over TLS 联网与重连，不顺手修改无关模块。记录 D20-deepen-003：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法自动化脚本与批处理，验收命令 `python3 tools/model_eval.py --candidates modelA,modelB --suite…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 model-deprecation-automation，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 538 示例：帧长 66 B、CRC16=0xBDFA、RSSI -83 dBm、退避 8 s、输入约 858 token/输出约 178 token（示例单价折算 USD 0.000471）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 538 示例：帧长 66 B、CRC16=0xBDFA、RSSI -83 dBm、退避 8 s、输入约 858 token/输出约 178 token（示例单价折算 USD 0.000471） 仅用于说明计算口径。核验口径 D20-deepen-003：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D20-deepen-003：先执行 `python3 tools/model_eval.py --candidates modelA,modelB --suite…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖截止日期纳入计划与异常路径；保留 `python3 tools/model_eval.py --candidates modelA,modelB --suite…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D20-deepen-003）：截止日期纳入计划；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D20-deepen-003）：等到下线当天才迁移；次级风险未评估兼容性。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D20-deepen-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D20-deepen-003）：下次重跑 `python3 tools/model_eval.py --candidates modelA,modelB --suite…`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D20-deepen-003）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与自动化脚本与批处理的路径改写后执行，输出与版本需保存到证据目录（记录 D20-deepen-003）（补充：见「深化：模型下线与迁移——面向MQTT/TLS的操作与验收——自动化脚本与批处理」）。

```bash
python3 tools/model_eval.py --candidates modelA,modelB --suite eval/network.json
grep -rn 'old-model-name' docs/ai-coding/ | wc -l
python3 tools/eval_gate.py --baseline baseline.json --current new.json
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
# 证据保存与校验：种子 538 示例：帧长 66 B、CRC16=0xBDFA、RSSI -83 dBm、退避 8 s、输入约 858 token/输出约 178 token（示例单价折算 USD 0.000471）
sha256sum evidence_D20-deepen-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D20-deepen-003）

```json
{
  "topic": "model-deprecation",
  "domain": "mqtt-tls",
  "steps": [
    "收集弃用通告与截止日期。",
    "跑替代模型对比评估。"
  ],
  "checks": [
    "截止日期纳入计划",
    "替代评估记录",
    "兼容性回归通过"
  ],
  "source": "OASIS MQTT 3.1.1 规范",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D20-deepen-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：模型下线与迁移——面向MQTT…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：模型下线与迁移——面向MQTT…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：模型下线与迁移——面向MQTT…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：模型下线与迁移——面向MQTT…」核对：截止日期纳入计划 | 是否满足「截止日期纳入计划」 | 命令 `python3 tools/model_eval.py --candidates… | 通过 / 需复核（D20-deepen-003） |
| 检查维度 5 | 「深化：模型下线与迁移——面向MQTT…」核对：替代评估记录 | 是否满足「替代评估记录」 | 命令 `python3 tools/model_eval.py --candidates… | 通过 / 需复核（D20-deepen-003） |

## 资源与成本口径（D20-deepen-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 858 token / 输出约 178 token | 按示例单价折算 USD 0.000471；种子 538 示例：帧长 66 B、CRC16=0xBDFA、RSSI -83 dBm、退避 8 s、输入约 858 token/输出约 178 token（示例单价折算 USD 0.000471） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -83 dBm，帧长 66 B，CRC16=0xBDFA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D20-deepen-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D20-deepen-003）

- **误区 1：** 把「等到下线当天才迁移」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D20-deepen-003）。纠正：未评估兼容性（记录 D20-deepen-003）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D20-deepen-003）。纠正：文档仍引用旧模型名（记录 D20-deepen-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未评估兼容性，必须保留失败输出与 diff（D20-deepen-003）。纠正：无回滚方案（记录 D20-deepen-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 538 示例：帧长 66 B、CRC16=0xBDFA、RSSI -83 dBm、退避 8 s、输入约 858 token/输出约 178 token（示例单价折算 USD 0.000471） 仅作口径说明，上板需仪器与环境记录（D20-deepen-003）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D20-deepen-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D20-deepen-003）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D20-deepen-003）。

## 交付前自查（D20-deepen-003）

- [ ] 截止日期纳入计划（D20-deepen-003）
- [ ] 替代评估记录（D20-deepen-003）
- [ ] 兼容性回归通过（D20-deepen-003）
- [ ] 文档同步（D20-deepen-003）
- [ ] 连续在线 24 h 无异常重连（D20-deepen-003）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D20-deepen-003）
- [ ] 已保存 `python3 tools/model_eval.py --candidates modelA,modelB --suite…` 的原始输出、退出码与版本/日期（2026-12-16…（D20-deepen-003）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D20-deepen-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D20-deepen-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D20-deepen-003）

## 相关页面（D20-deepen-003）

- 基础页：[r05-003-model-deprecation.md](r05-003-model-deprecation.md)
- 同模块关联：[r05-deepen-007-capture-tool-upgrade-mcp-perm.md](r05-deepen-007-capture-tool-upgrade-mcp-perm.md)
- 跨模块阅读 D03：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)

## 来源与核验日期（D20-deepen-003）

以下来源用于「深化：模型下线与迁移——面向MQTT/TLS的操作与验收——自动…」 口径核对（记录 D20-deepen-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-003）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-003）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-003）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-003）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-003）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-003）

---

**上一篇**：[GNSS/NFC/ESP-NOW 外设联调场景下的工具版本变更应对——弱网与并发压测](./r05-deepen-002-tool-version-change-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：API 弃用与迁移（LwIP/TCP）——团队交接与知识沉淀](./r05-deepen-004-api-deprecation-handoff.md)
