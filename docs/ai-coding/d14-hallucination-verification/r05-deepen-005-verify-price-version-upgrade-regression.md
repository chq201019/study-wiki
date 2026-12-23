---
title: "深化：MQTT/TLS项目价格/版本/许可核验指南——版本升级回归"
description: "版本升级回归：围绕「MQTT/TLS项目价格/版本/许可核验指南」补充 MQTT 3.1.1/5 over TLS 联网与重连场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d14-hallucination-verification/r05-005-verify-price-version.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MQTT/TLS项目价格/版本/许可核验指南——版本升级回归

「深化：MQTT/TLS项目价格/版本/许可核验指南——版本升级回归」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-deepen-005）。本页按版本升级回归组织：验收命令为 `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …`，通过标准为「来源/日期/适用版本齐全」，核验日期 2026-12-16；算例口径种子 4651 示例：帧长 99 B、CRC16=0xE2BB、RSSI -71 dBm、退避 2 s、输入约 771 token/输出约 451 token（示例单价折算 USD 0.000772）。

## 场景锚点与输入事实：深化：MQTT/TLS项目价格/版本…（D14-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D14-deepen-005 |
| 主题焦点 | 版本升级回归：围绕「MQTT/TLS项目价格/版本/许可核验指南」补充 MQTT 3.1.1/5 over TLS 联网与重连场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D14-deepen-005 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D14-deepen-005 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D14-deepen-005 |
| 主验证命令 | `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …` · 记录 D14-deepen-005 |
| 验收指标 | 来源/日期/适用版本齐全 · 记录 D14-deepen-005 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D14-deepen-005 |

## 现场速查卡：深化：MQTT/TLS项目价格/版本…（D14-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D14-deepen-005） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4651 示例：帧长 99 B、CRC16=0xE2BB、RSSI -71 dBm、退避 2 s、输入约 771 token/输出约 451 token（示例单价折算 USD 0.000772） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-deepen-005 的版本、链接与复查周期 |

## 具体事实（10 项）（D14-deepen-005）

- **事实 1：** 所有价格/版本/许可结论必须带官方来源 URL、访问日期 2026-12-16 与适用套餐/版本。（D14-deepen-005）
- **事实 2：** 区分订阅/按量/混合计费与免费额度；不要拿旧套餐价格当现状。（D14-deepen-005）
- **事实 3：** 开源许可证以官方仓库 LICENSE 为准，区分客户端与模型/服务条款。（D14-deepen-005）
- **事实 4：** 易变信息页每 30–90 天或条款变更时复查，过期则修订留痕。（D14-deepen-005）
- **事实 5：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D14-deepen-005）
- **事实 6：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D14-deepen-005）
- **事实 7：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D14-deepen-005）
- **事实 8：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D14-deepen-005）
- **事实 9：** 核验工具/模型价格、版本号、许可证与数据条款是否过期：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D14-deepen-005）
- **事实 10：** 种子 4651 示例：帧长 99 B、CRC16=0xE2BB、RSSI -71 dBm、退避 2 s、输入约 771 token/输出约 451 token（示例单价折算 USD 0.000772）（D14-deepen-005）

## 适用场景与风险边界：深化：MQTT/TLS项目价格/版本…（D14-deepen-005）

页面 D14-deepen-005 面向需要交付结果的读者：核心是 MQTT 3.1.1/5 over TLS 联网与重连的版本升级回归，参数按明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… 核对，种子 4651 示例：帧长 99 B、CRC16=0xE2BB、RSSI -71 dBm、退避 2 s、输入约 771 token/输出约 451 token（示例单价折算 USD 0.000772）。（记录 S4651-1300/1） 事实依据来自 OASIS MQTT 3.1.1 规范与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…。（记录 S4651-1300/2）

记录 D14-deepen-005 的关键前提：打开官方定价/文档/仓库 LICENSE 页面；对应 S4651-1300 的证据文件。对 D14-deepen-005 而言，记录变更并更新页面/事实卡，这是后续判定与回归的依据（S4651-1300）。现场记录要点：区分订阅/按量/混合计费与免费额度；不要拿旧套餐价格当现状。（D14-deepen-005）；填写时附上 D14-deepen-005 与编号 S4651-1300。

把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：开源许可证以官方仓库 LICENSE 为准，区分客户端与模型/服务条款。（D14-deepen-005），最终以 `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …` 输出复核（D14-deepen-005 / S4651-1300）。在执行记录中补充：MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0（补充：见「深化：MQTT/TLS项目价格/版本/许可核验指南——版本升级回归」）。（D14-deepen-005），并由 D14-deepen-005 的验收清单核对（S4651-1300）。记录 D14-deepen-005/S4651-1300 的示例参数：99 B 帧、0xE2BB 校验、-71 dBm、2 s 退避、771/451 token（USD 0.000772）。

风险前置检查：引用旧套餐价格；同时避免把开源客户端许可当模型许可。两项都要写成失败注入或回归用例（补充：见「深化：MQTT/TLS项目价格/版本/许可核验指南——版本升级回归」）。（记录 S4651-1300/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S4651-1300/4）

把以下内容写入 D14-deepen-005 的复现记录：MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D14-deepen-005）（S4651-1300）。从 MQTT 3.1.1/5 over TLS 联网与重连的观测点出发，核验工具/模型价格、版本号、许可证与数据条款是否过期：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D14-deepen-005）；D14-deepen-005 的复跑结果记入 S4651-1300。复核清单第 D14-deepen-005 项：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填（编号 S4651-1300）。本页 S4651-1300 复算样例：0xE2BB（CRC16）、99 B 载荷、-71 dBm、2 s、771/451 token、USD 0.000772，记录于 D14-deepen-005。

D14-deepen-005 记录的对象为 MQTT 3.1.1/5 over TLS 联网与重连，主验证命令 `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …`；本文用版本升级回归组织事实、操作与反例，种子 4651 示例：帧长 99 B、CRC16=0xE2BB、RSSI -71 dBm、退避 2 s、输入约 771 token/输出约 451 token（示例单价折算 USD 0.000772）。（记录 S4651-1300/5） 编号 S4651-1300（D14-deepen-005）的算例条件：CRC16=0xE2BB，帧长 99 B，信号 -71 dBm，重试退避 2 s，预算 771+451 token（USD 0.000772）。验收以「来源/日期/适用版本齐全」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S4651-1300/6）

记录 D14-deepen-005 的关键前提：keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1；对应 S4651-1300 的证据文件。把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：典型故障现象：CONNACK 0x05 not authorized，最终以 `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …` 输出复核（D14-deepen-005 / S4651-1300）（补充：见「深化：MQTT/TLS项目价格/版本/许可核验指南——版本升级回归」）。工作底稿里应保留这一条：典型故障现象：每 90 s 断线重连（D14-deepen-005 / S4651-1300）（补充：见「深化：MQTT/TLS项目价格/版本/许可核验指南——版本升级回归」）。

## 核心操作要点（8 条）（D14-deepen-005）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …` 的退出码/摘要，再决定是否修改配置或代码。记录 D14-deepen-005：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法版本升级回归，验收命令 `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …`。
2. **输入证据与上下文。** 把 OASIS MQTT 3.1.1 规范的适用版本、章节与本地 `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 verify-price-version-upgrade-regression，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 4651 示例：帧长 99 B、CRC16=0xE2BB、RSSI -71 dBm、退避 2 s、输入约 771 token/输出约 451 token（示例单价折算 USD 0.000772）。
3. **事实参数与口径。** 引用官方来源 OASIS MQTT 3.1.1 规范时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D14-deepen-005：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D14-deepen-005：先执行 `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖来源/日期/适用版本齐全与异常路径；保留 `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D14-deepen-005）：来源/日期/适用版本齐全；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D14-deepen-005）：引用旧套餐价格；次级风险把开源客户端许可当模型许可。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D14-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D14-deepen-005）：下次重跑 `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …`，更新来源日期与遗留项清单。

## 可执行示例与模板（D14-deepen-005）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与版本升级回归的路径改写后执行，输出与版本需保存到证据目录（记录 D14-deepen-005）。

```bash
curl -sL https://docs.anthropic.com/en/docs/claude-code/overview | head -20
curl -sL https://aider.chat/docs/ | head -20
python3 tools/volatile_check.py --since 2026-10-01
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
# 证据保存与校验：种子 4651 示例：帧长 99 B、CRC16=0xE2BB、RSSI -71 dBm、退避 2 s、输入约 771 token/输出约 451 token（示例单价折算 USD 0.000772）
sha256sum evidence_D14-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-deepen-005）

```json
{
  "topic": "verify-price-version",
  "domain": "mqtt-tls",
  "steps": [
    "打开官方定价/文档/仓库 LICENSE 页面。",
    "核对价格数字、版本、许可与日期。"
  ],
  "checks": [
    "来源/日期/适用版本齐全",
    "与官方页面一致",
    "修订记录留痕"
  ],
  "source": "OASIS MQTT 3.1.1 规范",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D14-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：MQTT/TLS项目价格/版本…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：MQTT/TLS项目价格/版本…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：MQTT/TLS项目价格/版本…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：MQTT/TLS项目价格/版本…」核对：来源/日期/适用版本齐全 | 是否满足「来源/日期/适用版本齐全」 | 命令 `curl -sL https://docs.anthropic.com/en/docs … | 通过 / 需复核（D14-deepen-005） |
| 检查维度 5 | 「深化：MQTT/TLS项目价格/版本…」核对：与官方页面一致 | 是否满足「与官方页面一致」 | 命令 `curl -sL https://docs.anthropic.com/en/docs … | 通过 / 需复核（D14-deepen-005） |

## 成本与时间口径（D14-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 771 token / 输出约 451 token | 按示例单价折算 USD 0.000772；种子 4651 示例：帧长 99 B、CRC16=0xE2BB、RSSI -71 dBm、退避 2 s、输入约 771 token/输出约 451 token（示例单价折算 USD 0.000772） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -71 dBm，帧长 99 B，CRC16=0xE2BB | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D14-deepen-005）

- **误区 1：** 把「引用旧套餐价格」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-deepen-005）。纠正：把开源客户端许可当模型许可（记录 D14-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D14-deepen-005）。纠正：未标注访问日期（记录 D14-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把开源客户端许可当模型许可，必须保留失败输出与 diff（D14-deepen-005）。纠正：未发现已改名的产品/模型（记录 D14-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4651 示例：帧长 99 B、CRC16=0xE2BB、RSSI -71 dBm、退避 2 s、输入约 771 token/输出约 451 token（示例单价折算 USD 0.000772） 仅作口径说明，上板需仪器与环境记录（D14-deepen-005）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D14-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-deepen-005）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D14-deepen-005）。

## 核对清单（D14-deepen-005）

- [ ] 来源/日期/适用版本齐全（D14-deepen-005）
- [ ] 与官方页面一致（D14-deepen-005）
- [ ] 修订记录留痕（D14-deepen-005）
- [ ] 复查周期执行（D14-deepen-005）
- [ ] 连续在线 24 h 无异常重连（D14-deepen-005）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D14-deepen-005）
- [ ] 已保存 `curl -sL https://docs.anthropic.com/en/docs/claude-code/overvi …` 的原始输出、退出码与版本/日期（2026-12-16…（D14-deepen-005）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D14-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-deepen-005）

## 关联页面（D14-deepen-005）

- 基础页：[r05-005-verify-price-version.md](r05-005-verify-price-version.md)
- 同模块关联：[r05-deepen-009-verify-formula-unit-automation.md](r05-deepen-009-verify-formula-unit-automation.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与访问日期（D14-deepen-005）

以下来源用于「深化：MQTT/TLS项目价格/版本/许可核验指南——版本升级回…」 口径核对（记录 D14-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-005）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-005）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-005）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-005）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-005）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-005）

---

**上一篇**：[专题：错误码核验（GNSS/NFC/ESP-NOW）——审计证据、合规与许可](./r05-deepen-004-verify-error-code-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[数据手册引用核验：LwIP/TCP 实战——跨工具同任务对照](./r05-deepen-006-verify-datasheet-citation-cross-tool.md)
