---
title: "中文术语一致性选型：MQTT/TLS 实战"
description: "评估模型对中英混排协议术语（Wi-Fi 配网、GATT、LwIP、CoAP）的翻译与一致性；结合 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 中文术语一致性选型：MQTT/TLS 实战

「中文术语一致性选型：MQTT/TLS 实战」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D11-new-006）。本页按中文术语一致性选型组织：验收命令为 `python3 tools/term_bench.py --glossary glossary.csv --suite zh…`，通过标准为「术语一致率达标」，核验日期 2026-12-16；算例口径种子 1708 示例：帧长 36 B、CRC16=0xE8EC、RSSI -43 dBm、退避 8 s、输入约 628 token/输出约 388 token（示例单价折算 USD 0.000654）。

## 对象、参数与验收锚点：中文术语一致性选型：MQTT/TLS…（D11-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D11-new-006 |
| 主题焦点 | 评估模型对中英混排协议术语（Wi-Fi 配网、GATT、LwIP、CoAP）的翻译与一致性；结合 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt /… · 记录 D11-new-006 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D11-new-006 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D11-new-006 |
| 主验证命令 | `python3 tools/term_bench.py --glossary glossary.csv --suite zh…` · 记录 D11-new-006 |
| 验收指标 | 术语一致率达标 · 记录 D11-new-006 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D11-new-006 |

## 关键字段与命令速查表：中文术语一致性选型：MQTT/TLS …（D11-new-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D11-new-006） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1708 示例：帧长 36 B、CRC16=0xE8EC、RSSI -43 dBm、退避 8 s、输入约 628 token/输出约 388 token（示例单价折算 USD 0.000654） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D11-new-006 的版本、链接与复查周期 |

## 可核验事实清单（D11-new-006）

- **事实 1：** 建立术语表（中文名/英文缩写/首次出现全称）并作为评估基准。（D11-new-006）
- **事实 2：** 测试翻译、摘要与日志解释中的术语一致率与缩写误译率。（D11-new-006）
- **事实 3：** 中英混排容易把 `Rx`（接收）与 `RX` 引脚、`AP`（接入点）与 `AP`（应用处理器）混淆，需上下文消歧。（D11-new-006）
- **事实 4：** 输出要求首次出现写全称+缩写，后文统一使用约定译名。（D11-new-006）
- **事实 5：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D11-new-006）
- **事实 6：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D11-new-006）
- **事实 7：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D11-new-006）
- **事实 8：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D11-new-006）
- **事实 9：** 评估模型对中英混排协议术语（Wi-Fi 配网、GATT、LwIP、CoAP）的翻译与一致性：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D11-new-006）
- **事实 10：** 种子 1708 示例：帧长 36 B、CRC16=0xE8EC、RSSI -43 dBm、退避 8 s、输入约 628 token/输出约 388 token（示例单价折算 USD 0.000654）（D11-new-006）

## 工程场景与边界条件：中文术语一致性选型：MQTT/TLS…（D11-new-006）

面向 MQTT 3.1.1/5 over TLS 联网与重连的「中文术语一致性选型：MQTT/TLS 实战」（D11-new-006）：先列中文术语一致性选型的输入/输出与判定阈值，再运行 `python3 tools/term_bench.py --glossary glossary.csv --suite zh…` 对照结果。（记录 S1708-9792/1） 事实依据来自 OASIS MQTT 3.1.1 规范与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…。（记录 S1708-9792/2）

对 D11-new-006 的验收而言，评估模型对中英混排协议术语（Wi-Fi 配网、GATT、LwIP、CoAP）的翻译与一致性：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D11-new-006）；核对通过后登记 S1708-9792。现场核对项（D11-new-006）：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填，同时保留 S1708-9792 的原始输出。具体到 D11-new-006：keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1。

把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志，最终以 `python3 tools/term_bench.py --glossary glossary.csv --suite zh…` 输出复核（D11-new-006 / S1708-9792）（补充：见「中文术语一致性选型：MQTT/TLS 实战」）。把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：典型故障现象：TLS 握手失败 -0x7280/cert verify failed，最终以 `python3 tools/term_bench.py --glossary glossary.csv --suite zh…` 输出复核（D11-new-006 / S1708-9792）（补充：见「中文术语一致性选型：MQTT/TLS 实战」）。示例值核对行（D11-new-006 / S1708-9792）：36 B、CRC16=0xE8EC、-43 dBm、退避 8 s、token 628/388、费用 USD 0.000654（补充：见「中文术语一致性选型：MQTT/TLS 实战」）。

如果 OASIS MQTT 3.1.1 规范的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「中文术语一致性选型：MQTT/TLS 实战」）。（记录 S1708-9792/3） 验收以「术语一致率达标」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S1708-9792/4）

复核清单第 D11-new-006 项：日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280（编号 S1708-9792）。结合中文术语一致性选型，日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0；若与预期不符，按 S1708-9792 回到原始证据定位（D11-new-006）。对 D11-new-006 的验收而言，同一文档 AP 含义混用；核对通过后登记 S1708-9792。示例值核对行（D11-new-006 / S1708-9792）：36 B、CRC16=0xE8EC、-43 dBm、退避 8 s、token 628/388、费用 USD 0.000654（补充：见「中文术语一致性选型：MQTT/TLS 实战」）。

D11-new-006 把「中文术语一致性选型：MQTT/TLS 实战」当作可验证工程：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法中文术语一致性选型，预算口径种子 1708 示例：帧长 36 B、CRC16=0xE8EC、RSSI -43 dBm、退避 8 s、输入约 628 token/输出约 388 token（示例单价折算 USD 0.000654）。（记录 S1708-9792/5） 本页 S1708-9792 复算样例：0xE8EC（CRC16）、36 B 载荷、-43 dBm、8 s、628/388 token、USD 0.000654，记录于 D11-new-006。验收以「术语一致率达标」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S1708-9792/6）

对 D11-new-006 的验收而言，让候选模型翻译/总结技术段落；核对通过后登记 S1708-9792。面向 MQTT 3.1.1/5 over TLS 联网与重连的交叉验证：建立术语表（中文名/英文缩写/首次出现全称）并作为评估基准。（D11-new-006），与 S1708-9792 对应的日志/抓包时间窗一并归档（D11-new-006）。将中英混排容易把 `Rx`（接收）与 `RX` 引脚、`AP`（接入点）与 `AP`（应用处理器）混淆，需上下文消歧。（D11-new-006） 列为 D11-new-006 的必填证据（编号 S1708-9792）。

## 核心操作要点（8 条）（D11-new-006）

1. **范围与完成定义。** 「中文术语一致性选型：MQTT/TLS 实战」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法中文术语一致性选型，禁止把示例值当实测，任何范围外优化另立任务。记录 D11-new-006：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法中文术语一致性选型，验收命令 `python3 tools/term_bench.py --glossary glossary.csv --suite zh…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 chinese-terminology-model，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 1708 示例：帧长 36 B、CRC16=0xE8EC、RSSI -43 dBm、退避 8 s、输入约 628 token/输出约 388 token（示例单价折算 USD 0.000654）。
3. **事实参数与口径。** 参数与寄存器以固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code… 为准，写清单位、位宽与条件（如明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…）；涉及写 1 清除/只读位需回读确认。核验口径 D11-new-006：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D11-new-006：先执行 `python3 tools/term_bench.py --glossary glossary.csv --suite zh…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖术语一致率达标与异常路径；保留 `python3 tools/term_bench.py --glossary glossary.csv --suite zh…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D11-new-006）：术语一致率达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D11-new-006）：把 Rx 误译为 RX 引脚；次级风险同一文档 AP 含义混用。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D11-new-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D11-new-006）：下次重跑 `python3 tools/term_bench.py --glossary glossary.csv --suite zh…`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D11-new-006）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与中文术语一致性选型的路径改写后执行，输出与版本需保存到证据目录（记录 D11-new-006）。

```bash
python3 tools/term_bench.py --glossary glossary.csv --suite zh_terms.json
grep -c '接入点\|AP' report.md
python3 tools/term_check.py report.md
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
# 证据保存与校验：种子 1708 示例：帧长 36 B、CRC16=0xE8EC、RSSI -43 dBm、退避 8 s、输入约 628 token/输出约 388 token（示例单价折算 USD 0.000654）
sha256sum evidence_D11-new-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D11-new-006）

```json
{
  "topic": "chinese-terminology-model",
  "domain": "mqtt-tls",
  "steps": [
    "整理 30+ 条术语与双关词表。",
    "让候选模型翻译/总结技术段落。"
  ],
  "checks": [
    "术语一致率达标",
    "双关词按上下文正确",
    "首现全称+缩写"
  ],
  "source": "OASIS MQTT 3.1.1 规范",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D11-new-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「中文术语一致性选型：MQTT/TLS 实战」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「中文术语一致性选型：MQTT/TLS 实战」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「中文术语一致性选型：MQTT/TLS 实战」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「中文术语一致性选型：MQTT/TLS 实战」核对：术语一致率达标 | 是否满足「术语一致率达标」 | 命令 `python3 tools/term_bench.py --glossary… | 通过 / 需复核（D11-new-006） |
| 检查维度 5 | 「中文术语一致性选型：MQTT/TLS 实战」核对：双关词按上下文正确 | 是否满足「双关词按上下文正确」 | 命令 `python3 tools/term_bench.py --glossary… | 通过 / 需复核（D11-new-006） |

## 资源与成本口径（D11-new-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 628 token / 输出约 388 token | 按示例单价折算 USD 0.000654；种子 1708 示例：帧长 36 B、CRC16=0xE8EC、RSSI -43 dBm、退避 8 s、输入约 628 token/输出约 388 token（示例单价折算 USD 0.000654） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -43 dBm，帧长 36 B，CRC16=0xE8EC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D11-new-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D11-new-006）

- **误区 1：** 把「把 Rx 误译为 RX 引脚」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D11-new-006）。纠正：同一文档 AP 含义混用（记录 D11-new-006）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D11-new-006）。纠正：英文缩写乱造中文（记录 D11-new-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖同一文档 AP 含义混用，必须保留失败输出与 diff（D11-new-006）。纠正：术语表未随版本更新（记录 D11-new-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1708 示例：帧长 36 B、CRC16=0xE8EC、RSSI -43 dBm、退避 8 s、输入约 628 token/输出约 388 token（示例单价折算 USD 0.000654） 仅作口径说明，上板需仪器与环境记录（D11-new-006）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D11-new-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D11-new-006）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D11-new-006）。

## 放行检查（D11-new-006）

- [ ] 术语一致率达标（D11-new-006）
- [ ] 双关词按上下文正确（D11-new-006）
- [ ] 首现全称+缩写（D11-new-006）
- [ ] 术语表版本化（D11-new-006）
- [ ] 连续在线 24 h 无异常重连（D11-new-006）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D11-new-006）
- [ ] 已保存 `python3 tools/term_bench.py --glossary glossary.csv --suite zh…` 的原始输出、退出码与版本/日期（2026-12-16…（D11-new-006）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D11-new-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D11-new-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D11-new-006）

## 相关条目（D11-new-006）

- 配套深化页：[r05-deepen-006-chinese-terminology-model-team-seat.md](r05-deepen-006-chinese-terminology-model-team-seat.md)
- 同模块关联：[r05-005-structured-output-model.md](r05-005-structured-output-model.md)
- 跨模块阅读 D14：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)

## 引用来源与核验（D11-new-006）

以下来源用于「中文术语一致性选型：MQTT/TLS 实战」 口径核对（记录 D11-new-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-006）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-006）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-006）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-006）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-006）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-006）

---

**上一篇**：[GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南](./r05-005-structured-output-model.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LwIP/TCP 协议栈与 Socket 排错场景下的私有化部署与数据边界选型](./r05-007-privacy-onprem.md)
