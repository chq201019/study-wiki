---
title: "GitHub Copilot CLI 配置与规则文件：GNSS/NFC/ESP-NOW 外设联调项目落地"
description: "围绕 GitHub Copilot CLI 的配置与规则文件：AGENTS.md/CLAUDE.md/.cursorrules/opencode.json 等规则文件中的网络调试约束、命令白名单与项目上下文，结合 GNSS/NFC/ESP-NOW 外设联调…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Copilot CLI 文档 · https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GitHub Copilot CLI 配置与规则文件：GNSS/NFC/ESP-NOW 外设联调项目落地

「GitHub Copilot CLI 配置与规则文件：GNSS/NFC/ESP-NOW 外设联调项目落地」不假设读者已记住手册细节，因此把对象「GitHub Copilot CLI（GNSS/NFC/ESP-NOW 外设联调场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-006）。本页按配置与规则文件组织：验收命令为 `copilot --version`，通过标准为「核验 GitHub Copilot CLI 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 4618 示例：帧长 66 B、CRC16=0x32EA、RSSI -93 dBm、退避 8 s、输入约 738 token/输出约 418 token（示例单价折算 USD 0.000723）。

## 场景锚点与输入事实：GitHub Copilot CLI…（D04-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot CLI（GNSS/NFC/ESP-NOW 外设联调场景） · 记录 D04-new-006 |
| 主题焦点 | 围绕 GitHub Copilot CLI 的配置与规则文件：AGENTS.md/CLAUDE.md/.cursorrules/opencode.json 等规则文件中的网络调试约束、命令白名单与项目上下文，结合… · 记录 D04-new-006 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D04-new-006 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D04-new-006 |
| 主验证命令 | `copilot --version` · 记录 D04-new-006 |
| 验收指标 | 核验 GitHub Copilot CLI 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-006 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D04-new-006 |

## 故障现象与参数对照：GitHub Copilot CLI…（D04-new-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D04-new-006） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4618 示例：帧长 66 B、CRC16=0x32EA、RSSI -93 dBm、退避 8 s、输入约 738 token/输出约 418 token（示例单价折算 USD 0.000723） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-006 的版本、链接与复查周期 |

## 可核验事实清单（D04-new-006）

- **事实 1：** 工具身份：GitHub Copilot CLI 属于终端编码代理，厂商 GitHub，适用版本 2026-12 当前公开版（D04-new-006）
- **事实 2：** 计费事实：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费。（D04-new-006）
- **事实 3：** 许可事实：专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发。（D04-new-006）
- **事实 4：** 数据条款：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。（D04-new-006）
- **事实 5：** 上下文限制：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用，具体窗口随所选模型变化。（D04-new-006）
- **事实 6：** 平台与模型：macOS、Linux、Windows；需要 GitHub 账户或令牌认证，可接入 MCP 工具。（D04-new-006）
- **事实 7：** 命令示例：`copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录。`（D04-new-006）
- **事实 8：** 权限与沙箱：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool 控制。（D04-new-006）
- **事实 9：** 补充能力与网络调试映射：支持 AGENTS.md/自定义指令、MCP 服务器与 --allow-tool 'shell(git:*)' 细粒度授权；CLI 与 IDE Copilot 共享账户策略。；本页角度配置与规则文件，场景 GNSS/NFC/ESP-NOW 外设联调（D04-new-006）
- **事实 10：** 官方来源：Copilot CLI 文档 https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli；核验日期 2026-12-16（D04-new-006）

## 适用场景与风险边界：GitHub Copilot CLI…（D04-new-006）

把「GitHub Copilot CLI 配置与规则文件：GNSS/NFC/ESP-NOW 外设联调项目落地」当作一次可复跑的小工程（D04-new-006）：对象 GitHub Copilot CLI（GNSS/NFC/ESP-NOW 外设联调场景），关键约束 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，并用配置与规则文件固定变量。（记录 S4618-6707/1） 把正常与异常现象都转为可判定条目，并保存到 GNSS/NFC/ESP-NOW 外设联调的证据目录；参数 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…。（记录 S4618-6707/2）

复核 D04-new-006 时逐字确认：用网络调试任务验证命令与输出（S4618-6707）。现场核对项（D04-new-006）：计费事实：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费。（D04-new-006），同时保留 S4618-6707 的原始输出。工作底稿里应保留这一条：数据条款：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。（D04-new-006）（D04-new-006 / S4618-6707）。

另一条可核验信息：上下文限制：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用，具体窗口随所选模型变化。（D04-new-006）；它决定 GNSS/NFC/ESP-NOW 外设联调的排错顺序与回退点（D04-new-006 / S4618-6707）（补充：见「GitHub Copilot CLI 配置与规则文件：GNSS/NFC/ESP-NOW 外设联调项目落地」）。把上述事实落到 GNSS/NFC/ESP-NOW 外设联调场景：命令示例：`copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录。`（D04-new-006），最终以 `copilot --version` 输出复核（D04-new-006 / S4618-6707）。对 D04-new-006 的预算口径（S4618-6707）：输入 738 token、输出 418 token、折算 USD 0.000723；伴随 0x32EA/66 B/-93 dBm/8 s 的复算参数。

把正常与异常现象都转为可判定条目，并保存到 GNSS/NFC/ESP-NOW 外设联调的证据目录；参数 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…（补充：见「GitHub Copilot CLI 配置与规则文件：GNSS/NFC/ESP-NOW 外设联调项目落地」）。（记录 S4618-6707/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 GNSS/NFC/ESP-NOW 外设联调故障先读本页清单避免重复踩坑。（记录 S4618-6707/4）

围绕 D04-new-006，补充能力与网络调试映射：支持 AGENTS.md/自定义指令、MCP 服务器与 --allow-tool 'shell(git:*)' 细粒度授权；CLI 与 IDE Copilot 共享账户策略。；本页角度配置与规则文件，场景 GNSS/NFC/ESP-NOW 外设联调（D04-new-006）；该条对应记录编号 S4618-6707。在 GNSS/NFC/ESP-NOW 外设联调任务里，GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道，随后用 D04-new-006/S4618-6707 的记录对照预期。本页证据要求写明：GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现，并据此记录 S4618-6707。本页 S4618-6707 复算样例：0x32EA（CRC16）、66 B 载荷、-93 dBm、8 s、738/418 token、USD 0.000723，记录于 D04-new-006。

对「GitHub Copilot CLI 配置与规则文件：GNSS/NFC/ESP-NOW 外设联调项目落地」而言（D04-new-006），最省时间的顺序是先核对 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，再按配置与规则文件执行并保留 `copilot --version` 的原始输出。（记录 S4618-6707/5） 对 D04-new-006 的预算口径（S4618-6707）：输入 738 token、输出 418 token、折算 USD 0.000723；伴随 0x32EA/66 B/-93 dBm/8 s 的复算参数。遗留项须写清影响范围、临时绕过方式与到期复查日；D04-new-006 记录不得只留结论。（记录 S4618-6707/6）

检查 D04-new-006 时不要漏掉：典型故障现象：GNSS 无定位/坐标跳变；把它对应到编号 S4618-6707 的命令输出。在 GNSS/NFC/ESP-NOW 外设联调任务里，典型故障现象：NFC 手机读不到标签，随后用 D04-new-006/S4618-6707 的记录对照预期。现场记录要点：日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A；填写时附上 D04-new-006 与编号 S4618-6707。

## 核心操作要点（8 条）（D04-new-006）

1. **范围与完成定义。** 处理「GitHub Copilot CLI 配置与规则文件：GNSS/NFC/ESP-NOW 外设联调项目落地」时先固定完成定义：以 `copilot --version` 复跑并满足「核验 GitHub Copilot CLI 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 GitHub Copilot CLI（GNSS/NFC/ESP-NOW 外设联调场景），不顺手修改无关模块。记录 D04-new-006：对象 GitHub Copilot CLI（GNSS/NFC/ESP-NOW 外设联调场景），方法配置与规则文件，验收命令 `copilot --version`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Copilot CLI 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-06-config-rule，来源锚点 Copilot CLI 文档，算例/预算种子 4618 示例：帧长 66 B、CRC16=0x32EA、RSSI -93 dBm、退避 8 s、输入约 738 token/输出约 418 token（示例单价折算 USD 0.000723）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 4618 示例：帧长 66 B、CRC16=0x32EA、RSSI -93 dBm、退避 8 s、输入约 738 token/输出约 418 token（示例单价折算 USD 0.000723） 仅用于说明计算口径。核验口径 D04-new-006：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D04-new-006：先执行 `copilot --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D04-new-006）：核验 GitHub Copilot CLI 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D04-new-006）：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用…；次级风险遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D04-new-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D04-new-006）：下次重跑 `copilot --version`，更新来源日期与遗留项清单。

## 可执行示例与模板（D04-new-006）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与配置与规则文件的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-006）。

```bash
copilot --version
copilot -p "修复 lint"
/model 切换模型
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
i2cdetect -y 1
# 证据保存与校验：种子 4618 示例：帧长 66 B、CRC16=0x32EA、RSSI -93 dBm、退避 8 s、输入约 738 token/输出约 418 token（示例单价折算 USD 0.000723）
sha256sum evidence_D04-new-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-006）

```json
{
  "tool": "GitHub Copilot CLI",
  "version": "2026-12 当前公开版",
  "aspect": "配置与规则文件",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool…",
  "data_terms": "遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。",
  "limit": "上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用，具体窗口随所选模型变化。"
}
```

## 证据与判定表（D04-new-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「GitHub Copilot CLI 配置与规则文件…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「GitHub Copilot CLI 配置与规则文件…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「GitHub Copilot CLI 配置与规则文件…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「GitHub Copilot CLI 配置与规则文件…」核对：核验 GitHub Copilot CLI 官方价格/版本/许可… | 是否满足「核验 GitHub Copilot CLI 官方价格/版本/许可/数据条款…」 | 命令 `copilot --version` 输出/日志 | 通过 / 需复核（D04-new-006） |
| 检查维度 5 | 「GitHub Copilot CLI 配置与规则文件…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `copilot --version` 输出/日志 | 通过 / 需复核（D04-new-006） |

## 资源与成本口径（D04-new-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 738 token / 输出约 418 token | 按示例单价折算 USD 0.000723；种子 4618 示例：帧长 66 B、CRC16=0x32EA、RSSI -93 dBm、退避 8 s、输入约 738 token/输出约 418 token（示例单价折算 USD 0.000723） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -93 dBm，帧长 66 B，CRC16=0x32EA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D04-new-006）

- **误区 1：** 把「默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-006）。纠正：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。（记录 D04-new-006）。
- **误区 2：** 未核对版本与来源就引用参数：Copilot CLI 文档的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D04-new-006）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D04-new-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI…，必须保留失败输出与 diff（D04-new-006）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4618 示例：帧长 66 B、CRC16=0x32EA、RSSI -93 dBm、退避 8 s、输入约 738 token/输出约 418 token（示例单价折算 USD 0.000723） 仅作口径说明，上板需仪器与环境记录（D04-new-006）。纠正：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用…（记录 D04-new-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-006）。纠正：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。（记录 D04-new-006）。

## 核对清单（D04-new-006）

- [ ] 核验 GitHub Copilot CLI 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-006）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-006）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-006）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-006）
- [ ] 命令可复制复跑并记录退出码（D04-new-006）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-006）
- [ ] 已保存 `copilot --version` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-006）
- [ ] 已核对 Copilot CLI 文档的适用版本/章节并标注来源（D04-new-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-006）

## 参考与互链（D04-new-006）

- 配套深化页：[r05-deepen-006-tool-06-config-rule-mcp-perm.md](r05-deepen-006-tool-06-config-rule-mcp-perm.md)
- 同模块关联：[r05-015-tool-15-team-cost-exit.md](r05-015-tool-15-team-cost-exit.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与核验日期（D04-new-006）

以下来源用于「GitHub Copilot CLI 配置与规则文件：GNSS…」 口径核对（记录 D04-new-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-006）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-006）
- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-006）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-006）

---

**上一篇**：[GitHub Copilot 团队策略、成本与退出迁移拆分与验收：AT/UART案例](./r05-005-tool-05-team-cost-exit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与网络沙箱手册：Cursor × BLE GATT/GAP 连接与通知](./r05-007-tool-07-permission-sandbox.md)
