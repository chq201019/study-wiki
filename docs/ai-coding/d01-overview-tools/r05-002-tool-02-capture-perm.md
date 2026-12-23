---
title: "OpenAI Codex CLI 抓包/串口命令审批与沙箱评估：从官方来源到无线项目验收"
description: "核验 OpenAI Codex CLI 在抓包/串口命令审批与沙箱上的事实与边界，并映射到 BLE GATT/GAP 连接与通知调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 定价 · https://openai.com/api/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenAI Codex CLI 抓包/串口命令审批与沙箱评估：从官方来源到无线项目验收

「OpenAI Codex CLI 抓包/串口命令审批与沙箱评估：从官方来源到无线项目验收」不假设读者已记住手册细节，因此把对象「OpenAI Codex CLI（BLE GATT/GAP 连接与通知场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-002）。本页按抓包/串口命令审批与沙箱组织：验收命令为 `codex --version`，通过标准为「核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 1203 示例：帧长 11 B、CRC16=0xDAC3、RSSI -88 dBm、退避 8 s、输入约 1523 token/输出约 363 token（示例单价折算 USD 0.000892）。

## 对象、参数与验收锚点：OpenAI Codex CLI 抓包…（D01-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（BLE GATT/GAP 连接与通知场景） · 记录 D01-new-002 |
| 主题焦点 | 核验 OpenAI Codex CLI 在抓包/串口命令审批与沙箱上的事实与边界，并映射到 BLE GATT/GAP 连接与通知调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期… · 记录 D01-new-002 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D01-new-002 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D01-new-002 |
| 主验证命令 | `codex --version` · 记录 D01-new-002 |
| 验收指标 | 核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-002 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D01-new-002 |

## 协议参数与错误码速查：OpenAI Codex CLI 抓包…（D01-new-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D01-new-002） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1203 示例：帧长 11 B、CRC16=0xDAC3、RSSI -88 dBm、退避 8 s、输入约 1523 token/输出约 363 token（示例单价折算 USD 0.000892） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-002 的版本、链接与复查周期 |

## 可核验事实清单（D01-new-002）

- **事实 1：** 工具身份：OpenAI Codex CLI 属于终端编码代理，厂商 OpenAI，适用版本 2026-12 当前稳定 CLI（D01-new-002）
- **事实 2：** 计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key 按每百万…（D01-new-002）
- **事实 3：** 许可事实：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API。（D01-new-002）
- **事实 4：** 数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。（D01-new-002）
- **事实 5：** 上下文限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。（D01-new-002）
- **事实 6：** 平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换。（D01-new-002）
- **事实 7：** 命令示例：`codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status 查看上下文。`（D01-new-002）
- **事实 8：** 权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径…（D01-new-002）
- **事实 9：** 补充能力与网络调试映射：配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持…；本页角度抓包/串口命令审批与沙箱，场景 BLE GATT/GAP 连接与通知（D01-new-002）
- **事实 10：** 官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D01-new-002）

## 问题背景与适用边界：OpenAI Codex CLI 抓包…（D01-new-002）

本页 D01-new-002 的讨论边界限定在 OpenAI Codex CLI（BLE GATT/GAP 连接与通知场景）：不做无关 refactor，只围绕抓包/串口命令审批与沙箱收集可验证证据，种子 1203 示例：帧长 11 B、CRC16=0xDAC3、RSSI -88 dBm、退避 8 s、输入约 1523 token/输出约 363 token（示例单价折算 USD 0.000892）。（记录 S1203-3658/1） 团队复用时把本页的检查清单和模板放入 BLE GATT/GAP 连接与通知的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S1203-3658/2）

复核 D01-new-002 时逐字确认：规则文件/配置与当前版本字段一致（S1203-3658）。对 D01-new-002 的验收而言，抓包/日志输出脱敏且不含 token 或密码；核对通过后登记 S1203-3658。对 D01-new-002 而言，按最小权限配置规则/沙箱并测试越界，这是后续判定与回归的依据（S1203-3658）。

面向 BLE GATT/GAP 连接与通知的交叉验证：用网络调试任务验证命令与输出，与 S1203-3658 对应的日志/抓包时间窗一并归档（D01-new-002）。结合 BLE GATT/GAP 连接与通知的现场条件，计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key 按每百万…（D01-new-002）；在 D01-new-002 中以 `codex --version` 复验并登记 S1203-3658。记录 D01-new-002/S1203-3658 的示例参数：11 B 帧、0xDAC3 校验、-88 dBm、8 s 退避、1523/363 token（USD 0.000892）（补充：见「OpenAI Codex CLI 抓包/串口命令审批与沙箱评估：从官方来源到无线项目验收」）。

风险前置检查：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱…；同时避免登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…（补充：见「OpenAI Codex CLI 抓包/串口命令审批与沙箱评估：从官方来源到无线项目验收」）。两项都要写成失败注入或回归用例（补充：见「OpenAI Codex CLI 抓包/串口命令审批与沙箱评估：从官方来源到无线项目验收」）。（记录 S1203-3658/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S1203-3658/4）

现场核对项（D01-new-002）：数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。（D01-new-002），同时保留 S1203-3658 的原始输出。结合 BLE GATT/GAP 连接与通知的现场条件，平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换。（D01-new-002）；在 D01-new-002 中以 `codex --version` 复验并登记 S1203-3658。复核清单第 D01-new-002 项：权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径…（D01-new-002）（编号 S1203-3658）。记录 D01-new-002/S1203-3658 的示例参数：11 B 帧、0xDAC3 校验、-88 dBm、8 s 退避、1523/363 token（USD 0.000892）（补充：见「OpenAI Codex CLI 抓包/串口命令审批与沙箱评估：从官方来源到无线项目验收」）。

页面 D01-new-002 以 OpenAI Codex CLI（BLE GATT/GAP 连接与通知场景） 为中心，不做范围外改动；主线抓包/串口命令审批与沙箱，种子 1203 示例：帧长 11 B、CRC16=0xDAC3、RSSI -88 dBm、退避 8 s、输入约 1523 token/输出约 363 token（示例单价折算 USD 0.000892）。（记录 S1203-3658/5） 编号 S1203-3658（D01-new-002）的算例条件：CRC16=0xDAC3，帧长 11 B，信号 -88 dBm，重试退避 8 s，预算 1523+363 token（USD 0.000892）。完成后把本页 D01-new-002 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S1203-3658/6）

本页证据要求写明：官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D01-new-002），并据此记录 S1203-3658。针对抓包/串口命令审批与沙箱的落地：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F；把 D01-new-002 的判定结果写入 S1203-3658。检查 D01-new-002 时不要漏掉：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流；把它对应到编号 S1203-3658 的命令输出。

## 落地步骤要点（8 条）（D01-new-002）

1. **范围与完成定义。** 处理「OpenAI Codex CLI 抓包/串口命令审批与沙箱评估：从官方来源到无线项目验收」时先固定完成定义：以 `codex --version` 复跑并满足「核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 OpenAI Codex CLI（BLE GATT/GAP 连接与通知场景），不顺手修改无关模块。记录 D01-new-002：对象 OpenAI Codex CLI（BLE GATT/GAP 连接与通知场景），方法抓包/串口命令审批与沙箱，验收命令 `codex --version`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Codex CLI 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-02-capture-perm，来源锚点 Codex CLI 文档，算例/预算种子 1203 示例：帧长 11 B、CRC16=0xDAC3、RSSI -88 dBm、退避 8 s、输入约 1523 token/输出约 363 token（示例单价折算 USD 0.000892）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 1203 示例：帧长 11 B、CRC16=0xDAC3、RSSI -88 dBm、退避 8 s、输入约 1523 token/输出约 363 token（示例单价折算 USD 0.000892） 仅用于说明计算口径。核验口径 D01-new-002：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `codex --version` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D01-new-002：先执行 `codex --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `codex --version` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D01-new-002）：核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D01-new-002）：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱…；次级风险登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 1203 示例：帧长 11 B、CRC16=0xDAC3、RSSI -88 dBm、退避 8 s、输入约 1523 token/输出约 363 token（示例单价折算 USD 0.000892） 记录。边界记录（D01-new-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D01-new-002）：下次重跑 `codex --version`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D01-new-002）

以下命令按 BLE GATT/GAP 连接与通知与抓包/串口命令审批与沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-002）（补充：见「OpenAI Codex CLI 抓包/串口命令审批与沙箱评估：从官方来源到无线项目验收」）。

```bash
codex --version
codex "修复失败测试"
codex --ask-for-approval on-request
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
# 证据保存与校验：种子 1203 示例：帧长 11 B、CRC16=0xDAC3、RSSI -88 dBm、退避 8 s、输入约 1523 token/输出约 363 token（示例单价折算 USD 0.000892）
sha256sum evidence_D01-new-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-002）

```json
{
  "tool": "OpenAI Codex CLI",
  "version": "2026-12 当前稳定 CLI",
  "aspect": "抓包/串口命令审批与沙箱",
  "price_reviewed_at": "2026-12-16",
  "permission": "approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与…",
  "data_terms": "登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。",
  "limit": "上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。"
}
```

## 证据与判定表（D01-new-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「OpenAI Codex CLI 抓包…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「OpenAI Codex CLI 抓包…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「OpenAI Codex CLI 抓包…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「OpenAI Codex CLI 抓包…」核对：核验 OpenAI Codex CLI 官方价格/版本/许可… | 是否满足「核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款… | 命令 `codex --version` 输出/日志 | 通过 / 需复核（D01-new-002） |
| 检查维度 5 | 「OpenAI Codex CLI 抓包…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `codex --version` 输出/日志 | 通过 / 需复核（D01-new-002） |

## token/重试预算表（D01-new-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1523 token / 输出约 363 token | 按示例单价折算 USD 0.000892；种子 1203 示例：帧长 11 B、CRC16=0xDAC3、RSSI -88 dBm、退避 8 s、输入约 1523 token/输出约 363 token（示例单价折算 USD 0.000892） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -88 dBm，帧长 11 B，CRC16=0xDAC3 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D01-new-002）

- **误区 1：** 把「approval 模式含 suggest/auto-edit/full-auto 语义…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-002）。纠正：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束…（记录 D01-new-002）。
- **误区 2：** 未核对版本与来源就引用参数：Codex CLI 文档的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D01-new-002）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D01-new-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖登录 ChatGPT 账户时按 OpenAI 数据条款；API…，必须保留失败输出与 diff（D01-new-002）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1203 示例：帧长 11 B、CRC16=0xDAC3、RSSI -88 dBm、退避 8 s、输入约 1523 token/输出约 363 token（示例单价折算 USD 0.000892） 仅作口径说明，上板需仪器与环境记录（D01-new-002）。纠正：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置…（记录 D01-new-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-002）。纠正：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束…（记录 D01-new-002）。

## 放行检查（D01-new-002）

- [ ] 核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-002）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-002）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-002）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-002）
- [ ] 命令可复制复跑并记录退出码（D01-new-002）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-002）
- [ ] 已保存 `codex --version` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-002）
- [ ] 已核对 Codex CLI 文档的适用版本/章节并标注来源（D01-new-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-002）

## 参考与互链（D01-new-002）

- 配套深化页：[r05-deepen-002-tool-02-capture-perm-team-seat.md](r05-deepen-002-tool-02-capture-perm-team-seat.md)
- 同模块关联：[r05-006-tool-06-audit-license.md](r05-006-tool-06-audit-license.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与核验日期（D01-new-002）

以下来源用于「OpenAI Codex CLI 抓包/串口命令审批与沙箱评估…」 口径核对（记录 D01-new-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-002）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-002）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-002）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-002）

---

**上一篇**：[r05-001-tool-01-egress-offline](./r05-001-tool-01-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向联网固件团队的 OpenAI Codex Cloud MCP 工具权限与数据外发核对](./r05-003-tool-03-mcp-perm.md)
