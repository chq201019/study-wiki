---
title: "深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦」补充 MQTT 3.1.1/5 over TLS 联网与重连场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "mqtt-tls", "topic/mqtt", "topic/tls"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d08-ai-refactoring/r05-007-hal-abstraction.md"
sources:
  - "OASIS MQTT 3.1.1 规范 · https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OASIS MQTT 5.0 规范 · https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF MQTT 客户端文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_tls 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "mosquitto_sub 手册页 · https://mosquitto.org/man/mosquitto_sub-1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 8446 TLS 1.3 · https://www.rfc-editor.org/rfc/rfc8446.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦——MCP 工具权限与数据外发

「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「MQTT 3.1.1/5 over TLS 联网与重连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D08-deepen-007）。本页按 MCP 工具权限与数据外发组织：验收命令为 `grep -rn '#include "esp_' src/`，通过标准为「业务层无平台头文件」，核验日期 2026-12-16；算例口径种子 8764 示例：帧长 12 B、CRC16=0x077C、RSSI -59 dBm、退避 16 s、输入约 684 token/输出约 244 token（示例单价折算 USD 0.000498）。

## 工程锚点表：深化：MQTT 3.1.1/5 over…（D08-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | MQTT 3.1.1/5 over TLS 联网与重连 · 记录 D08-deepen-007 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦」补充 MQTT 3.1.1/5 over TLS 联网与重连场景的失败证据、对比维度… · 记录 D08-deepen-007 |
| 关键参数/锚点 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加… · 记录 D08-deepen-007 |
| 寄存器/环境/约束 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… · 记录 D08-deepen-007 |
| 主验证命令 | `grep -rn '#include "esp_' src/` · 记录 D08-deepen-007 |
| 验收指标 | 业务层无平台头文件 · 记录 D08-deepen-007 |
| 适用版本/核验日期 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 +…；核验日期：2026-12-16 · 记录 D08-deepen-007 |

## 故障现象与参数对照：深化：MQTT 3.1.1/5 over…（D08-deepen-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + esp-mqtt / STM32G4+W5500 + 轻量 MQTT / Linux mosquitto / nRF52840 + Zephyr MQTT | 页面对象 MQTT/TLS（D08-deepen-007） |
| 关键参数与范围 | 明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | keepalive 60 s → 客户端至少每 30–60 s 发 PINGREQ；重连退避 1/2/4/8/16/30 s+抖动；TLS 握手 0.3–2 s；QoS1 重传需 DUP=1 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 3.3 V 供电 10 µF+100 nF、天线净空、UART 日志 TX/RX、可选 SE 芯片/安全元件 I2C 存证书与私钥 | 按板级设计与数据手册检查 |
| 常用命令 | openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2 ; mosquitto_sub -h broker.example -p 8883 --cafile ca.crt… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (5120) mqtt_client: Error transport connect, err=0x7280 ; E (5130) esp-tls: mbedtls_x509_crt_verify failed -0x2D00 ; I (6010) mqtt_client: MQTT_EVENT_CONNECTED… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8764 示例：帧长 12 B、CRC16=0x077C、RSSI -59 dBm、退避 16 s、输入约 684 token/输出约 244 token（示例单价折算 USD 0.000498） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | mqtt311；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D08-deepen-007 的版本、链接与复查周期 |

## 事实与参数记录（D08-deepen-007）

- **事实 1：** HAL 接口按最小能力拆分（send/recv/get_status/reset/power），避免一个巨接口。（D08-deepen-007）
- **事实 2：** 业务层只依赖 HAL 接口，不直接包含 ESP-IDF/STM32 HAL 头文件。（D08-deepen-007）
- **事实 3：** 提供主机 mock HAL 用于单元测试与故障注入。（D08-deepen-007）
- **事实 4：** HAL 实现需处理超时/错误返回，不吞错误。（D08-deepen-007）
- **事实 5：** MQTT 固定头首字节高 4 位为报文类型，低 4 位为标志；PUBLISH 中 DUP 为 bit3、QoS 为 bit2–1、RETAIN 为 bit0。（D08-deepen-007）
- **事实 6：** Remaining Length 使用变长编码，1 字节最大 127，2 字节最大 16,383，4 字节最大 268,435,455；128 编码为 0x80 0x01。（D08-deepen-007）
- **事实 7：** MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D08-deepen-007）
- **事实 8：** MQTT 5.0 Reason Code 包括 0x00 Success、0x10 No matching subscribers、0x87 Not authorized、0x8E Session taken over、0x97 Quota exceeded。（D08-deepen-007）
- **事实 9：** 把射频/以太网/模组访问抽成 HAL 接口，便于换芯片与主机模拟测试：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D08-deepen-007）
- **事实 10：** 种子 8764 示例：帧长 12 B、CRC16=0x077C、RSSI -59 dBm、退避 16 s、输入约 684 token/输出约 244 token（示例单价折算 USD 0.000498）（D08-deepen-007）

## 对象拆解与边界：深化：MQTT 3.1.1/5 over…（D08-deepen-007）

把「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦——MCP…」当作一次可复跑的小工程（D08-deepen-007）：对象 MQTT 3.1.1/5 over TLS 联网与重连，关键约束明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，并用 MCP 工具权限与数据外发固定变量。（记录 S8764-6670/1） 执行顺序采用单变量：先记录基线 `grep -rn '#include "esp_' src/`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S8764-6670/2）

将 MQTT 3.1.1 CONNACK 返回码：0x00 接收、0x01 协议版本不支持、0x02 客户端 ID 非法、0x03 服务不可用、0x04 用户名或密码错误、0x05 未授权。（D08-deepen-007） 列为 D08-deepen-007 的必填证据（编号 S8764-6670）。把以下内容写入 D08-deepen-007 的复现记录：把射频/以太网/模组访问抽成 HAL 接口，便于换芯片与主机模拟测试：本页采用 MQTT 3.1.1/5 over TLS 联网与重连作为落地对象，示例值均标注条件（D08-deepen-007）（S8764-6670）。把以下内容写入 D08-deepen-007 的复现记录：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加 Reason Code/Properties；TLS 1.2/1.3、SNI 必填（S8764-6670）。

从风险控制角度，固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code 0x00/0x87/0x8E/0x97；TLS 扩展 SNI type=0、ALPN type=16；在 D08-deepen-007 中把它写成失败注入或回归用例（S8764-6670）。把上述事实落到 MQTT 3.1.1/5 over TLS 联网与重连场景：Mosquitto broker + 自签 CA（openssl）+ Wireshark 抓 8883 + 可断网路由器 + 串口日志，最终以 `grep -rn '#include "esp_' src/` 输出复核（D08-deepen-007 / S8764-6670）（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦——MCP 工具权限与数据外发」）。编号 S8764-6670（D08-deepen-007）的算例条件：CRC16=0x077C，帧长 12 B，信号 -59 dBm，重试退避 16 s，预算 684+244 token（USD 0.000498）。

执行顺序采用单变量：先记录基线 `grep -rn '#include "esp_' src/`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦——MCP 工具权限与数据外发」）。（记录 S8764-6670/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S8764-6670/4）

本页证据要求写明：典型故障现象：TLS 握手失败 -0x7280/cert verify failed，并据此记录 S8764-6670。结合 MQTT 3.1.1/5 over TLS 联网与重连的现场条件，日志样例：E (5120) mqtt_client: Error transport connect, err=0x7280；在 D08-deepen-007 中以 `grep -rn '#include "esp_' src/` 复验并登记 S8764-6670。围绕 D08-deepen-007，日志样例：I (6010) mqtt_client: MQTT_EVENT_CONNECTED session_present=0；该条对应记录编号 S8764-6670。记录 D08-deepen-007/S8764-6670 的示例参数：12 B 帧、0x077C 校验、-59 dBm、16 s 退避、684/244 token（USD 0.000498）。

对「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦——MCP…」而言（D08-deepen-007），最省时间的顺序是先核对明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…，再按 MCP 工具权限与数据外发执行并保留 `grep -rn '#include "esp_' src/` 的原始输出。（记录 S8764-6670/5） 记录 D08-deepen-007/S8764-6670 的示例参数：12 B 帧、0x077C 校验、-59 dBm、16 s 退避、684/244 token（USD 0.000498）。本页 D08-deepen-007 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S8764-6670/6）

记录 D08-deepen-007 的关键前提：mock 与真实行为偏差大；对应 S8764-6670 的证据文件。在 MQTT 3.1.1/5 over TLS 联网与重连任务里，主机测试覆盖率 ≥70%，随后用 D08-deepen-007/S8764-6670 的记录对照预期。记录 D08-deepen-007 的关键前提：故障注入可替换 mock；对应 S8764-6670 的证据文件。

## 落地步骤要点（8 条）（D08-deepen-007）

1. **范围与完成定义。** 「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦——MCP…」的第一约束是边界：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 MCP 工具权限与数据外发，禁止把示例值当实测，任何范围外优化另立任务。记录 D08-deepen-007：对象 MQTT 3.1.1/5 over TLS 联网与重连，方法 MCP 工具权限与数据外发，验收命令 `grep -rn '#include "esp_' src/`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 OASIS MQTT 3.1.1 规范，噪声日志先裁剪并保留行号。本页输入标识 hal-abstraction-mcp-perm，来源锚点 OASIS MQTT 3.1.1 规范，算例/预算种子 8764 示例：帧长 12 B、CRC16=0x077C、RSSI -59 dBm、退避 16 s、输入约 684 token/输出约 244 token（示例单价折算 USD 0.000498）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8764 示例：帧长 12 B、CRC16=0x077C、RSSI -59 dBm、退避 16 s、输入约 684 token/输出约 244 token（示例单价折算 USD 0.000498） 仅用于说明计算口径。核验口径 D08-deepen-007：明文 1883、TLS 8883；Keep Alive 0–65535 s 常用 60 s；MQTT 3.1.1 Remaining Length 1–4 字节最大 268,435,455；MQTT 5 增加…；寄存器/字段固定头 byte1：type(7–4)+flags(3–0)；PUBLISH flags DUP(bit3)/QoS(bit2–1)/RETAIN(bit0)；CONNACK 3.1.1 返回码 0x00–0x05；MQTT 5 Reason Code…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D08-deepen-007：先执行 `grep -rn '#include "esp_' src/` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D08-deepen-007）：业务层无平台头文件；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D08-deepen-007）：HAL 泄漏芯片细节导致难移植；次级风险 mock 与真实行为偏差大。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D08-deepen-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `grep -rn '#include "esp_' src/` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D08-deepen-007）：下次重跑 `grep -rn '#include "esp_' src/`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D08-deepen-007）

以下命令按 MQTT 3.1.1/5 over TLS 联网与重连与 MCP 工具权限与数据外发的路径改写后执行，输出与版本需保存到证据目录（记录 D08-deepen-007）（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦——MCP 工具权限与数据外发」）。

```bash
grep -rn '#include "esp_' src/
pytest tests/hal -q --cov=src/hal
idf.py build
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
mosquitto_sub -h broker.example -p 8883 --cafile ca.crt -t 'sensors/#' -q 1 -v -d
# 证据保存与校验：种子 8764 示例：帧长 12 B、CRC16=0x077C、RSSI -59 dBm、退避 16 s、输入约 684 token/输出约 244 token（示例单价折算 USD 0.000498）
sha256sum evidence_D08-deepen-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D08-deepen-007）

```json
{
  "topic": "hal-abstraction",
  "domain": "mqtt-tls",
  "steps": [
    "列出业务直接调用的 SDK API。",
    "定义 HAL 接口并实现目标平台与 mock。"
  ],
  "checks": [
    "业务层无平台头文件",
    "主机测试覆盖率 ≥70%",
    "换目标仅改 HAL 实现"
  ],
  "source": "OASIS MQTT 3.1.1 规范",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D08-deepen-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：MQTT 3.1.1/5 over TLS…」核对：CONNACK 0x05 | 用户名/密码或 ACL 不允许 | broker 日志 + mosquitto_sub -d | 凭据正确且 ACL 放行发布/订阅主题 |
| 检查维度 2 | 「深化：MQTT 3.1.1/5 over TLS…」核对：TLS 校验失败 | 系统时间未同步、CA 不匹配或缺少 SNI | openssl s_client + 串口日志 | 证书链校验通过且 NotBefore/NotAfter 覆盖当前时间 |
| 检查维度 3 | 「深化：MQTT 3.1.1/5 over TLS…」核对：周期性断线 | Keep Alive 期间无 PINGREQ 或网络 NAT 超时 | 抓包看 PINGREQ/PINGRESP | 每个 keepalive 窗口内至少一次 PINGREQ |
| 检查维度 4 | 「深化：MQTT 3.1.1/5 over TLS…」核对：业务层无平台头文件 | 是否满足「业务层无平台头文件」 | 命令 `grep -rn '#include "esp_' src/` 输出/日志 | 通过 / 需复核（D08-deepen-007） |
| 检查维度 5 | 「深化：MQTT 3.1.1/5 over TLS…」核对：主机测试覆盖率 ≥70% | 是否满足「主机测试覆盖率 ≥70%」 | 命令 `grep -rn '#include "esp_' src/` 输出/日志 | 通过 / 需复核（D08-deepen-007） |

## 时间窗口与预算（D08-deepen-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 684 token / 输出约 244 token | 按示例单价折算 USD 0.000498；种子 8764 示例：帧长 12 B、CRC16=0x077C、RSSI -59 dBm、退避 16 s、输入约 684 token/输出约 244 token（示例单价折算 USD 0.000498） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -59 dBm，帧长 12 B，CRC16=0x077C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D08-deepen-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D08-deepen-007）

- **误区 1：** 把「HAL 泄漏芯片细节导致难移植」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D08-deepen-007）。纠正：mock 与真实行为偏差大（记录 D08-deepen-007）。
- **误区 2：** 未核对版本与来源就引用参数：OASIS MQTT 3.1.1 规范的适用版本/章节需与 MQTT 3.1.1/5 over TLS 联网与重连匹配（D08-deepen-007）。纠正：HAL 接口过粗无法注入故障（记录 D08-deepen-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 mock 与真实行为偏差大，必须保留失败输出与 diff（D08-deepen-007）。纠正：错误码未统一（记录 D08-deepen-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8764 示例：帧长 12 B、CRC16=0x077C、RSSI -59 dBm、退避 16 s、输入约 684 token/输出约 244 token（示例单价折算 USD 0.000498） 仅作口径说明，上板需仪器与环境记录（D08-deepen-007）。纠正：未做 SNTP 时间同步导致证书有效期检查失败（记录 D08-deepen-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D08-deepen-007）。纠正：CA 证书未烧录或用错 SNI/域名（记录 D08-deepen-007）。

## 交付前自查（D08-deepen-007）

- [ ] 业务层无平台头文件（D08-deepen-007）
- [ ] 主机测试覆盖率 ≥70%（D08-deepen-007）
- [ ] 换目标仅改 HAL 实现（D08-deepen-007）
- [ ] 故障注入可替换 mock（D08-deepen-007）
- [ ] 连续在线 24 h 无异常重连（D08-deepen-007）
- [ ] 断网恢复后 30 s 内自动重连并收到离线消息（D08-deepen-007）
- [ ] 已保存 `grep -rn '#include "esp_' src/` 的原始输出、退出码与版本/日期（2026-12-16）（D08-deepen-007）
- [ ] 已核对 OASIS MQTT 3.1.1 规范的适用版本/章节并标注来源（D08-deepen-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D08-deepen-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D08-deepen-007）

## 关联页面（D08-deepen-007）

- 基础页：[r05-007-hal-abstraction.md](r05-007-hal-abstraction.md)
- 同模块关联：[r05-deepen-004-ble-callback-refactor-handoff.md](r05-deepen-004-ble-callback-refactor-handoff.md)
- 跨模块阅读 D11：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)

## 引用来源与核验（D08-deepen-007）

以下来源用于「深化：MQTT 3.1.1/5 over TLS…」 口径核对（记录 D08-deepen-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦——MCP 工具权限与数据外发」）。

- OASIS MQTT 3.1.1 规范：[https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-007）
- OASIS MQTT 5.0 规范：[https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-007）
- ESP-IDF MQTT 客户端文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/mqtt.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-007）
- ESP-IDF esp_tls 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_tls.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-007）
- mosquitto_sub 手册页：[https://mosquitto.org/man/mosquitto_sub-1.html](https://mosquitto.org/man/mosquitto_sub-1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-007）
- RFC 8446 TLS 1.3：[https://www.rfc-editor.org/rfc/rfc8446.html](https://www.rfc-editor.org/rfc/rfc8446.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-007）

---

**上一篇**：[全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战——抓包/串口命令](./r05-deepen-006-global-state-to-context-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[表驱动状态机重构——面向LwIP/TCP的操作与验收——模型路由、上下文窗口与长日志](./r05-deepen-008-table-driven-statemachine-routing-context.md)
