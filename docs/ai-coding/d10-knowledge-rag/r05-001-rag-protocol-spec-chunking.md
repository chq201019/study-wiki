---
title: "协议规范切块策略：RTOS 网络崩溃 R05 实战"
description: "按章节/条款/报文结构切分 MQTT/CoAP/TLS 等规范，保留条款号与上下文；结合 联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r05", "知识库与 RAG", "新写", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 协议规范切块策略：RTOS 网络崩溃 R05 实战

「协议规范切块策略：RTOS 网络崩溃 R05 实战」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-new-001）。 本页按 协议规范切块策略 组织：验收命令为 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc`，通过标准为「块边界与章节一致」，核验日期 2026-12-16；算例口径 种子 214 示例：帧长 102 B、CRC16=0xB9F6、RSSI -89 dBm、退避 16 s、输入约 534 token/输出约 334 token（示例单价折算 USD 0.000561）。

## 工程锚点表：协议规范切块策略：RTOS 网络崩溃…（D10-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D10-new-001 |
| 主题焦点 | 按章节/条款/报文结构切分 MQTT/CoAP/TLS 等规范，保留条款号与上下文；结合 联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4… · 记录 D10-new-001 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D10-new-001 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D10-new-001 |
| 主验证命令 | `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc` · 记录 D10-new-001 |
| 验收指标 | 块边界与章节一致 · 记录 D10-new-001 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D10-new-001 |

## 参数、时序与日志速查：协议规范切块策略：RTOS 网络崩溃 R05…（D10-new-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D10-new-001） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 214 示例：帧长 102 B、CRC16=0xB9F6、RSSI -89 dBm、退避 16 s、输入约 534 token/输出约 334 token（示例单价折算 USD 0.000561） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-new-001 的版本、链接与复查周期 |

## 可核验事实（10 条）（D10-new-001）

- **事实 1：** 按标题层级与条款号切块（如 RFC 章节 §3.1），块大小 300–800 字并保留父标题路径。（D10-new-001）
- **事实 2：** 表格与位域图不拆散；ABNF/字节布局保持完整代码块。（D10-new-001）
- **事实 3：** 每块元数据含文档名、版本/RFC 号、章节、URL 与生效日期。（D10-new-001）
- **事实 4：** 相邻块加重叠 50–100 字，跨块引用用条款号跳转。（D10-new-001）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D10-new-001）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D10-new-001）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D10-new-001）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）。（D10-new-001）
- **事实 9：** 按章节/条款/报文结构切分 MQTT/CoAP/TLS 等规范，保留条款号与上下文：本页采用 联网任务 HardFault/竞态/栈溢出 作为落地对象，示例值均标注条件（D10-new-001）
- **事实 10：** 种子 214 示例：帧长 102 B、CRC16=0xB9F6、RSSI -89 dBm、退避 16 s、输入约 534 token/输出约 334 token（示例单价折算 USD 0.000561）（D10-new-001）

## 工程边界与上下文：协议规范切块策略：RTOS 网络崩溃…（D10-new-001）

把「协议规范切块策略：RTOS 网络崩溃 R05 实战」当作一次可复跑的小工程（D10-new-001）：对象 联网任务 HardFault/竞态/栈溢出，关键约束 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，并用 协议规范切块策略 固定变量。（记录 S0214-6381/1） 如果 ESP-IDF Fatal Errors 文档 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S0214-6381/2）

在 D10-new-001 的核查（编号 S0214-6381）中，CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D10-new-001）。 在 D10-new-001 的核查（编号 S0214-6381）中，按章节/条款/报文结构切分 MQTT/CoAP/TLS 等规范，保留条款号与上下文：本页采用 联网任务 HardFault/竞态/栈溢出 作为落地对象，示例值均标注条件（D10-new-001）。 现场核对项（D10-new-001）：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程，同时保留 S0214-6381 的原始输出。

从 联网任务 HardFault/竞态/栈溢出 的观测点出发，Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace；D10-new-001 的复跑结果记入 S0214-6381。 针对 协议规范切块策略 的落地：J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计；把 D10-new-001 的判定结果写入 S0214-6381。 本页 S0214-6381 复算样例：0xB9F6（CRC16）、102 B 载荷、-89 dBm、16 s、534/334 token、USD 0.000561，记录于 D10-new-001。

关键参数包括 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，寄存器/协议字段涉及 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「协议规范切块策略：RTOS 网络崩溃 R05 实战」）。（记录 S0214-6381/3） 完成后把本页 D10-new-001 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S0214-6381/4）

本页证据要求写明：典型故障现象：任务卡死但看门狗未触发，并据此记录 S0214-6381。 结合 联网任务 HardFault/竞态/栈溢出 的现场条件，日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.；在 D10-new-001 中以 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc` 复验并登记 S0214-6381。 现场核对项（D10-new-001）：日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260，同时保留 S0214-6381 的原始输出。 本页 D10-new-001 的种子算例（S0214-6381）：帧长 102 B、CRC16=0xB9F6、RSSI -89 dBm、退避 16 s、输入约 534 token/输出约 334 token（USD 0.000561）。

「协议规范切块策略：RTOS 网络崩溃 R05 实战」是 D10-new-001 的核心记录：对象 联网任务 HardFault/竞态/栈溢出，方法 协议规范切块策略，所有数值均标注来源/测试条件，种子 214 示例：帧长 102 B、CRC16=0xB9F6、RSSI -89 dBm、退避 16 s、输入约 534 token/输出约 334 token（示例单价折算 USD 0.000561）。（记录 S0214-6381/5） 本页 D10-new-001 的种子算例（S0214-6381）：帧长 102 B、CRC16=0xB9F6、RSSI -89 dBm、退避 16 s、输入约 534 token/输出约 334 token（USD 0.000561）。 本页 D10-new-001 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S0214-6381/6）

对 D10-new-001 的验收而言，元数据缺版本无法判断适用性；核对通过后登记 S0214-6381。 针对 协议规范切块策略 的落地：解析规范目录树与条款编号；把 D10-new-001 的判定结果写入 S0214-6381。 在 D10-new-001 的核查（编号 S0214-6381）中，抽样核对 chunk 与原文逐字一致。

## 落地步骤要点（8 条）（D10-new-001）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc` 的退出码/摘要，再决定是否修改配置或代码。 记录 D10-new-001：对象 联网任务 HardFault/竞态/栈溢出，方法 协议规范切块策略，验收命令 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Fatal Errors 文档，噪声日志先裁剪并保留行号。 本页输入标识 rag-protocol-spec-chunking，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算 种子 214 示例：帧长 102 B、CRC16=0xB9F6、RSSI -89 dBm、退避 16 s、输入约 534 token/输出约 334 token（示例单价折算 USD 0.000561）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 214 示例：帧长 102 B、CRC16=0xB9F6、RSSI -89 dBm、退避 16 s、输入约 534 token/输出约 334 token（示例单价折算 USD 0.000561） 仅用于说明计算口径。 核验口径 D10-new-001：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D10-new-001：先执行 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D10-new-001）：块边界与章节一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：按固定字数硬切导致条款断裂；次级风险：表格错位。两者都应写成反例/失败注入并加入回归集。 反例记录（D10-new-001）：按固定字数硬切导致条款断裂；次级风险 表格错位。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 214 示例：帧长 102 B、CRC16=0xB9F6、RSSI -89 dBm、退避 16 s、输入约 534 token/输出约 334 token（示例单价折算 USD 0.000561） 记录。 边界记录（D10-new-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D10-new-001）：下次重跑 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D10-new-001）

以下命令按 联网任务 HardFault/竞态/栈溢出 与 协议规范切块策略 的路径改写后执行，输出与版本需保存到证据目录（记录 D10-new-001）（补充：见「协议规范切块策略：RTOS 网络崩溃 R05 实战」）。

```bash
python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc
grep -n '^3\.1\|^4\.2' rfc7252.txt | head -30
python3 -m tools.rag_eval --topk 5 --queries eval_rfc7252.json
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 214 示例：帧长 102 B、CRC16=0xB9F6、RSSI -89 dBm、退避 16 s、输入约 534 token/输出约 334 token（示例单价折算 USD 0.000561）
sha256sum evidence_D10-new-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-new-001）

```json
{
  "topic": "rag-protocol-spec-chunking",
  "domain": "rtos-net-crash",
  "steps": [
    "解析规范目录树与条款编号。",
    "按条款/表格边界切块并写元数据。"
  ],
  "checks": [
    "块边界与章节一致",
    "元数据完整",
    "原文一致率 100%"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D10-new-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「协议规范切块策略：RTOS 网络崩溃 R05 实战」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「协议规范切块策略：RTOS 网络崩溃 R05 实战」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「协议规范切块策略：RTOS 网络崩溃 R05 实战」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「协议规范切块策略：RTOS 网络崩溃 R05 实战」核对：块边界与章节一致 | 是否满足「块边界与章节一致」 | 命令 `python3 tools/chunk_spec.py rfc7252.txt… | 通过 / 需复核（D10-new-001） |
| 检查维度 5 | 「协议规范切块策略：RTOS 网络崩溃 R05 实战」核对：元数据完整 | 是否满足「元数据完整」 | 命令 `python3 tools/chunk_spec.py rfc7252.txt… | 通过 / 需复核（D10-new-001） |

## 时间窗口与预算（D10-new-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 534 token / 输出约 334 token | 按示例单价折算 USD 0.000561；种子 214 示例：帧长 102 B、CRC16=0xB9F6、RSSI -89 dBm、退避 16 s、输入约 534 token/输出约 334 token（示例单价折算 USD 0.000561） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -89 dBm，帧长 102 B，CRC16=0xB9F6 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-new-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D10-new-001）

- **误区 1：** 把「按固定字数硬切导致条款断裂」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-new-001）。 纠正：表格错位（记录 D10-new-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档 的适用版本/章节需与 联网任务 HardFault/竞态/栈溢出 匹配（D10-new-001）。 纠正：元数据缺版本无法判断适用性（记录 D10-new-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 表格错位，必须保留失败输出与 diff（D10-new-001）。 纠正：把旧版 RFC 当现行规范（记录 D10-new-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 214 示例：帧长 102 B、CRC16=0xB9F6、RSSI -89 dBm、退避 16 s、输入约 534 token/输出约 334 token（示例单价折算 USD 0.000561） 仅作口径说明，上板需仪器与环境记录（D10-new-001）。 纠正：网络回调中阻塞/递归导致栈溢出（记录 D10-new-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-new-001）。 纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D10-new-001）。

## 验收核对表（D10-new-001）

- [ ] 块边界与章节一致（D10-new-001）
- [ ] 元数据完整（D10-new-001）
- [ ] 原文一致率 100%（D10-new-001）
- [ ] 召回评估达标（D10-new-001）
- [ ] 24 h 压力测试 0 HardFault（D10-new-001）
- [ ] 所有任务水线 ≥25%（D10-new-001）
- [ ] 已保存 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc` 的原始输出、退出码与版本/日期（2026-12-16）（D10-new-001）
- [ ] 已核对 ESP-IDF Fatal Errors 文档 的适用版本/章节并标注来源（D10-new-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-new-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-new-001）

## 相关条目（D10-new-001）

- R05 配套深化页：[r05-deepen-001-rag-protocol-spec-chunking-automation.md](r05-deepen-001-rag-protocol-spec-chunking-automation.md)
- R05 原位补强原页：[r01-006-datasheet-retrieval.md](r01-006-datasheet-retrieval.md)
- 同模块关联：[r05-003-rag-pcap-log-retrieval.md](r05-003-rag-pcap-log-retrieval.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 引用来源与核验（D10-new-001）

以下来源用于「协议规范切块策略：RTOS 网络崩溃 R05 实战」R05 口径核对（记录 D10-new-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-001）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-001）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-001）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-001）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-001）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-001）
