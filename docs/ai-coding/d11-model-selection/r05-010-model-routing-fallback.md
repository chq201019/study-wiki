---
title: "MQTT/TLS项目模型路由与降级回退指南"
description: "为调试任务配置主/备模型路由、超时降级与质量监控；结合 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840…（核验日期 2026-12-16）。"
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

# MQTT/TLS项目模型路由与降级回退指南

「MQTT/TLS项目模型路由与降级回退指南」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D11-new-010）。本页按模型路由与降级回退组织：验收命令为 `python3 tools/router_sim.py --scenario primary_timeout`，通过标准为「主模型故障 5 s 内切换」，核验日期 2026-12-16；算例口径种子 2096 示例：帧长 64 B、CRC16=0x5930、RSSI -46 dBm、退避 2 s、输入约 1016 token/输出约 296 token（示例单价折算 USD 0.00066）。

## 对象、参数与验收锚点：MQTT/TLS项目模型路由与降级回退指…（D11-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D11-new-010 |
| 主题焦点 | 为调试任务配置主/备模型路由、超时降级与质量监控；结合 MQTT 3.1.1/5 over TLS 联网与重连（ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT /… · 记录 D11-new-010 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D11-new-010 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D11-new-010 |
| 主验证命令 | `python3 tools/router_sim.py --scenario primary_timeout` · 记录 D11-new-010 |
| 验收指标 | 主模型故障 5 s 内切换 · 记录 D11-new-010 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D11-new-010 |

## 参数、时序与日志速查：MQTT/TLS项目模型路由与降级回退指南（D11-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D11-new-010） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2096 示例：帧长 64 B、CRC16=0x5930、RSSI -46 dBm、退避 2 s、输入约 1016 token/输出约 296 token（示例单价折算 USD 0.00066） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D11-new-010 的版本、链接与复查周期 |

## 本页事实清单（D11-new-010）

- **事实 1：** 按任务类型/数据密级/上下文长度路由：机密→本地，长日志→长上下文模型，简单分类→小模型。（D11-new-010）
- **事实 2：** 主模型超时/限流/错误率升高时自动切备用，设置熔断与恢复探测。（D11-new-010）
- **事实 3：** 记录每次路由决策与结果，定期评估备用模型质量差距。（D11-new-010）
- **事实 4：** 降级时告知用户限制（如仅本地证据、无工具调用）而非静默降质。（D11-new-010）
- **事实 5：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D11-new-010）
- **事实 6：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D11-new-010）
- **事实 7：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D11-new-010）
- **事实 8：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D11-new-010）
- **事实 9：** 为调试任务配置主/备模型路由、超时降级与质量监控：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D11-new-010）
- **事实 10：** 种子 2096 示例：帧长 64 B、CRC16=0x5930、RSSI -46 dBm、退避 2 s、输入约 1016 token/输出约 296 token（示例单价折算 USD 0.00066）（D11-new-010）

## 场景拆解与适用边界：MQTT/TLS项目模型路由与降级回退指…（D11-new-010）

D11-new-010 把「MQTT/TLS项目模型路由与降级回退指南」当作可验证工程：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法模型路由与降级回退，预算口径种子 2096 示例：帧长 64 B、CRC16=0x5930、RSSI -46 dBm、退避 2 s、输入约 1016 token/输出约 296 token（示例单价折算 USD 0.00066）。（记录 S2096-1150/1） 把正常与异常现象都转为可判定条目，并保存到 MQTT 3.1.1/5 over TLS 联网与重连的证据目录；参数明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…。（记录 S2096-1150/2）

工作底稿里应保留这一条：降级时告知用户限制（如仅本地证据、无工具调用）而非静默降质。（D11-new-010）（D11-new-010 / S2096-1150）。复核清单第 D11-new-010 项：Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D11-new-010）（编号 S2096-1150）。把以下内容写入 D11-new-010 的复现记录：MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D11-new-010）（S2096-1150）。

从 MQTT 3.1.1/5 over TLS 联网与重连的观测点出发，为调试任务配置主/备模型路由、超时降级与质量监控：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D11-new-010）；D11-new-010 的复跑结果记入 S2096-1150。另一条可核验信息：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填；它决定 MQTT 3.1.1/5 over TLS 联网与重连的排错顺序与回退点（D11-new-010 / S2096-1150）（补充：见「MQTT/TLS项目模型路由与降级回退指南」）。本页 D11-new-010 的种子算例（S2096-1150）：帧长 64 B、CRC16=0x5930、RSSI -46 dBm、退避 2 s、输入约 1016 token/输出约 296 token（USD 0.00066）（补充：见「MQTT/TLS项目模型路由与降级回退指南」）。

如果 OASIS MQTT 3.1.1 规范的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「MQTT/TLS项目模型路由与降级回退指南」）。（记录 S2096-1150/3） 完成后把本页 D11-new-010 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S2096-1150/4）

现场记录要点：keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1；填写时附上 D11-new-010 与编号 S2096-1150。从风险控制角度，典型故障现象：CONNACK 0x05 not authorized；在 D11-new-010 中把它写成失败注入或回归用例（S2096-1150）。现场核对项（D11-new-010）：典型故障现象：每 90 s 断线重连，同时保留 S2096-1150 的原始输出。本页 D11-new-010 的种子算例（S2096-1150）：帧长 64 B、CRC16=0x5930、RSSI -46 dBm、退避 2 s、输入约 1016 token/输出约 296 token（USD 0.00066）（补充：见「MQTT/TLS项目模型路由与降级回退指南」）。

阅读「MQTT/TLS项目模型路由与降级回退指南」（D11-new-010）前先确认明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按模型路由与降级回退收集证据并运行 `python3 tools/router_sim.py --scenario primary_timeout`。（记录 S2096-1150/5） 记录 D11-new-010/S2096-1150 的示例参数：64 B 帧、0x5930 校验、-46 dBm、2 s 退避、1016/296 token（USD 0.00066）。验收以「主模型故障 5 s 内切换」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S2096-1150/6）

现场记录要点：日志样例：E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00；填写时附上 D11-new-010 与编号 S2096-1150。面向 MQTT 3.1.1/5 over TLS 联网与重连的交叉验证：主模型故障 5 s 内切换，与 S2096-1150 对应的日志/抓包时间窗一并归档（D11-new-010）。将故障注入（429/超时）验证切换列为 D11-new-010 的必填证据（编号 S2096-1150）。

## 方法要点（8 条）（D11-new-010）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/router_sim.py --scenario primary_timeout` 的退出码/摘要，再决定是否修改配置或代码。记录 D11-new-010：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法模型路由与降级回退，验收命令 `python3 tools/router_sim.py --scenario primary_timeout`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 model-routing-fallback，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 2096 示例：帧长 64 B、CRC16=0x5930、RSSI -46 dBm、退避 2 s、输入约 1016 token/输出约 296 token（示例单价折算 USD 0.00066）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 2096 示例：帧长 64 B、CRC16=0x5930、RSSI -46 dBm、退避 2 s、输入约 1016 token/输出约 296 token（示例单价折算 USD 0.00066） 仅用于说明计算口径。核验口径 D11-new-010：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/router_sim.py --scenario primary_timeout` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D11-new-010：先执行 `python3 tools/router_sim.py --scenario primary_timeout` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D11-new-010）：主模型故障 5 s 内切换；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D11-new-010）：无限重试主模型拖垮队列；次级风险降级后功能缺失未提示。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D11-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/router_sim.py --scenario primary_timeout` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D11-new-010）：下次重跑 `python3 tools/router_sim.py --scenario primary_timeout`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D11-new-010）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与模型路由与降级回退的路径改写后执行，输出与版本需保存到证据目录（记录 D11-new-010）。

```bash
python3 tools/router_sim.py --scenario primary_timeout
grep -n 'fallback\|circuit' src/router/*.py
pytest tests/test_router_fallback.py -q
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
# 证据保存与校验：种子 2096 示例：帧长 64 B、CRC16=0x5930、RSSI -46 dBm、退避 2 s、输入约 1016 token/输出约 296 token（示例单价折算 USD 0.00066）
sha256sum evidence_D11-new-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D11-new-010）

```json
{
  "topic": "model-routing-fallback",
  "domain": "mqtt-tls",
  "steps": [
    "定义路由表与优先级。",
    "实现超时/熔断/重试与降级提示。"
  ],
  "checks": [
    "主模型故障 5 s 内切换",
    "降级提示清晰",
    "备用质量基线达标"
  ],
  "source": "OASIS MQTT 3.1.1 规范",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D11-new-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「MQTT/TLS项目模型路由与降级回退指南」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「MQTT/TLS项目模型路由与降级回退指南」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「MQTT/TLS项目模型路由与降级回退指南」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「MQTT/TLS项目模型路由与降级回退指南」核对：主模型故障 5 s 内切换 | 是否满足「主模型故障 5 s 内切换」 | 命令 `python3 tools/router_sim.py --scenario… | 通过 / 需复核（D11-new-010） |
| 检查维度 5 | 「MQTT/TLS项目模型路由与降级回退指南」核对：降级提示清晰 | 是否满足「降级提示清晰」 | 命令 `python3 tools/router_sim.py --scenario… | 通过 / 需复核（D11-new-010） |

## token/重试预算表（D11-new-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1016 token / 输出约 296 token | 按示例单价折算 USD 0.00066；种子 2096 示例：帧长 64 B、CRC16=0x5930、RSSI -46 dBm、退避 2 s、输入约 1016 token/输出约 296 token（示例单价折算 USD 0.00066） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -46 dBm，帧长 64 B，CRC16=0x5930 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D11-new-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D11-new-010）

- **误区 1：** 把「无限重试主模型拖垮队列」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D11-new-010）。纠正：降级后功能缺失未提示（记录 D11-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D11-new-010）。纠正：备用模型质量差未评估（记录 D11-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖降级后功能缺失未提示，必须保留失败输出与 diff（D11-new-010）。纠正：路由决策无日志（记录 D11-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2096 示例：帧长 64 B、CRC16=0x5930、RSSI -46 dBm、退避 2 s、输入约 1016 token/输出约 296 token（示例单价折算 USD 0.00066） 仅作口径说明，上板需仪器与环境记录（D11-new-010）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D11-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D11-new-010）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D11-new-010）。

## 签字前检查（D11-new-010）

- [ ] 主模型故障 5 s 内切换（D11-new-010）
- [ ] 降级提示清晰（D11-new-010）
- [ ] 备用质量基线达标（D11-new-010）
- [ ] 路由日志完整（D11-new-010）
- [ ] 连续在线 24 h 无异常重连（D11-new-010）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D11-new-010）
- [ ] 已保存 `python3 tools/router_sim.py --scenario primary_timeout` 的原始输出、退出码与版本/日期（2026-12-16）（D11-new-010）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D11-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D11-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D11-new-010）

## 关联页面（D11-new-010）

- 同模块关联：[r05-008-offline-intranet-model.md](r05-008-offline-intranet-model.md)
- 跨模块阅读 D14：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)

## 来源与访问日期（D11-new-010）

以下来源用于「MQTT/TLS项目模型路由与降级回退指南」 口径核对（记录 D11-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-010）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-010）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-010）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-010）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-010）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-010）

---

**上一篇**：[专题：延迟/吞吐/成本匹配（GNSS/NFC/ESP-NOW）](./r05-009-latency-cost-match.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[本地模型 vs 云端模型协议分析选型：GNSS/NFC/ESP-NOW 实战——团](./r05-deepen-001-local-vs-cloud-protocol-handoff.md)
