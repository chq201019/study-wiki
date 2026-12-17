---
title: "深化：协议规范切块策略：RTOS 网络崩溃 R05 实战——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「协议规范切块策略：RTOS 网络崩溃 R05 实战」补充 联网任务 HardFault/竞态/栈溢出 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r05", "知识库与 RAG", "深化", "r05-独立深化", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md"
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：协议规范切块策略：RTOS 网络崩溃 R05 实战——自动化脚本与批处理

「深化：协议规范切块策略：RTOS 网络崩溃 R05 实战——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-deepen-001）。 本页按 自动化脚本与批处理 组织：验收命令为 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc`，通过标准为「块边界与章节一致」，核验日期 2026-12-16；算例口径 种子 227 示例：帧长 115 B、CRC16=0xE7F3、RSSI -47 dBm、退避 4 s、输入约 547 token/输出约 347 token（示例单价折算 USD 0.00058）。

## 对象、参数与验收锚点：深化：协议规范切块策略：RTOS…（D10-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D10-deepen-001 |
| 主题焦点 | 自动化脚本与批处理：围绕「协议规范切块策略：RTOS 网络崩溃 R05 实战」补充 联网任务 HardFault/竞态/栈溢出 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D10-deepen-001 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D10-deepen-001 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D10-deepen-001 |
| 主验证命令 | `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc` · 记录 D10-deepen-001 |
| 验收指标 | 块边界与章节一致 · 记录 D10-deepen-001 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D10-deepen-001 |

## 现场速查卡：深化：协议规范切块策略：RTOS 网络崩溃…（D10-deepen-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D10-deepen-001） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 227 示例：帧长 115 B、CRC16=0xE7F3、RSSI -47 dBm、退避 4 s、输入约 547 token/输出约 347 token（示例单价折算 USD 0.00058） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-deepen-001 的版本、链接与复查周期 |

## 数据与来源事实（D10-deepen-001）

- **事实 1：** 按标题层级与条款号切块（如 RFC 章节 §3.1），块大小 300–800 字并保留父标题路径。（D10-deepen-001）
- **事实 2：** 表格与位域图不拆散；ABNF/字节布局保持完整代码块。（D10-deepen-001）
- **事实 3：** 每块元数据含文档名、版本/RFC 号、章节、URL 与生效日期。（D10-deepen-001）
- **事实 4：** 相邻块加重叠 50–100 字，跨块引用用条款号跳转。（D10-deepen-001）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D10-deepen-001）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D10-deepen-001）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D10-deepen-001）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）。（D10-deepen-001）
- **事实 9：** 按章节/条款/报文结构切分 MQTT/CoAP/TLS 等规范，保留条款号与上下文：本页采用 联网任务 HardFault/竞态/栈溢出 作为落地对象，示例值均标注条件（D10-deepen-001）
- **事实 10：** 种子 227 示例：帧长 115 B、CRC16=0xE7F3、RSSI -47 dBm、退避 4 s、输入约 547 token/输出约 347 token（示例单价折算 USD 0.00058）（D10-deepen-001）

## 场景说明与限制条件：深化：协议规范切块策略：RTOS…（D10-deepen-001）

阅读「深化：协议规范切块策略：RTOS 网络崩溃 R05 实战——自动化脚本与批处理」（D10-deepen-001）前先确认 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，再按 自动化脚本与批处理 收集证据并运行 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc`。（记录 S0227-6101/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S0227-6101/2）

围绕 D10-deepen-001，日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260；该条对应记录编号 S0227-6101。 现场核对项（D10-deepen-001）：元数据缺版本无法判断适用性，同时保留 S0227-6101 的原始输出。 记录 D10-deepen-001 的关键前提：解析规范目录树与条款编号；对应 S0227-6101 的证据文件。

把上述事实落到 联网任务 HardFault/竞态/栈溢出 场景：按条款/表格边界切块并写元数据，最终以 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc` 输出复核（D10-deepen-001 / S0227-6101）。 执行 自动化脚本与批处理 时注意：按标题层级与条款号切块（如 RFC 章节 §3.1），块大小 300–800 字并保留父标题路径。（D10-deepen-001）；最终由 D10-deepen-001 的清单核验（S0227-6101）（补充：见「深化：协议规范切块策略：RTOS 网络崩溃 R05 实战——自动化脚本与批处理」）。 本页 D10-deepen-001 的种子算例（S0227-6101）：帧长 115 B、CRC16=0xE7F3、RSSI -47 dBm、退避 4 s、输入约 547 token/输出约 347 token（USD 0.00058）。

执行顺序采用单变量：先记录基线 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「深化：协议规范切块策略：RTOS 网络崩溃 R05 实战——自动化脚本与批处理」）。（记录 S0227-6101/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 联网任务 HardFault/竞态/栈溢出 故障先读本页清单避免重复踩坑。（记录 S0227-6101/4）

围绕 D10-deepen-001，每块元数据含文档名、版本/RFC 号、章节、URL 与生效日期。（D10-deepen-001）；该条对应记录编号 S0227-6101（补充：见「深化：协议规范切块策略：RTOS 网络崩溃 R05 实战——自动化脚本与批处理」）。 执行 自动化脚本与批处理 时注意：Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D10-deepen-001）；最终由 D10-deepen-001 的清单核验（S0227-6101）（补充：见「深化：协议规范切块策略：RTOS 网络崩溃 R05 实战——自动化脚本与批处理」）。 围绕 D10-deepen-001，CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D10-deepen-001）；该条对应记录编号 S0227-6101（补充：见「深化：协议规范切块策略：RTOS 网络崩溃 R05 实战——自动化脚本与批处理」）。 记录 D10-deepen-001/S0227-6101 的示例参数：115 B 帧、0xE7F3 校验、-47 dBm、4 s 退避、547/347 token（USD 0.00058）。

页面 D10-deepen-001 以 联网任务 HardFault/竞态/栈溢出 为中心，不做范围外改动；主线 自动化脚本与批处理，种子 227 示例：帧长 115 B、CRC16=0xE7F3、RSSI -47 dBm、退避 4 s、输入约 547 token/输出约 347 token（示例单价折算 USD 0.00058）。（记录 S0227-6101/5） 记录 D10-deepen-001/S0227-6101 的示例参数：115 B 帧、0xE7F3 校验、-47 dBm、4 s 退避、547/347 token（USD 0.00058）。 完成后把本页 D10-deepen-001 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S0227-6101/6）

检查 D10-deepen-001 时不要漏掉：按章节/条款/报文结构切分 MQTT/CoAP/TLS 等规范，保留条款号与上下文：本页采用 联网任务 HardFault/竞态/栈溢出 作为落地对象，示例值均标注条件（D10-deepen-001）；把它对应到编号 S0227-6101 的命令输出。 从 联网任务 HardFault/竞态/栈溢出 的观测点出发，任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程；D10-deepen-001 的复跑结果记入 S0227-6101。 现场记录要点：panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs；填写时附上 D10-deepen-001 与编号 S0227-6101。

## 关键结论与口径（8 条）（D10-deepen-001）

1. **范围与完成定义。** 「深化：协议规范切块策略：RTOS 网络崩溃 R05 实战——自动化脚本与批处理」的第一约束是边界：对象 联网任务 HardFault/竞态/栈溢出，方法 自动化脚本与批处理，禁止把示例值当实测，任何范围外优化另立任务。 记录 D10-deepen-001：对象 联网任务 HardFault/竞态/栈溢出，方法 自动化脚本与批处理，验收命令 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 rag-protocol-spec-chunking-automation，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算 种子 227 示例：帧长 115 B、CRC16=0xE7F3、RSSI -47 dBm、退避 4 s、输入约 547 token/输出约 347 token（示例单价折算 USD 0.00058）。
3. **事实参数与口径。** 参数与寄存器以 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 为准，写清单位、位宽与条件（如 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…）；涉及写 1 清除/只读位需回读确认。 核验口径 D10-deepen-001：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D10-deepen-001：先执行 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D10-deepen-001）：块边界与章节一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D10-deepen-001）：按固定字数硬切导致条款断裂；次级风险 表格错位。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D10-deepen-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D10-deepen-001）：下次重跑 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D10-deepen-001）

以下命令按 联网任务 HardFault/竞态/栈溢出 与 自动化脚本与批处理 的路径改写后执行，输出与版本需保存到证据目录（记录 D10-deepen-001）（补充：见「深化：协议规范切块策略：RTOS 网络崩溃 R05 实战——自动化脚本与批处理」）。

```bash
python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc
grep -n '^3\.1\|^4\.2' rfc7252.txt | head -30
python3 -m tools.rag_eval --topk 5 --queries eval_rfc7252.json
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 227 示例：帧长 115 B、CRC16=0xE7F3、RSSI -47 dBm、退避 4 s、输入约 547 token/输出约 347 token（示例单价折算 USD 0.00058）
sha256sum evidence_D10-deepen-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-deepen-001）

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

## 判定矩阵与证据（D10-deepen-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：协议规范切块策略：RTOS 网络崩溃 R05…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「深化：协议规范切块策略：RTOS 网络崩溃 R05…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「深化：协议规范切块策略：RTOS 网络崩溃 R05…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「深化：协议规范切块策略：RTOS 网络崩溃 R05…」核对：块边界与章节一致 | 是否满足「块边界与章节一致」 | 命令 `python3 tools/chunk_spec.py rfc7252.txt… | 通过 / 需复核（D10-deepen-001） |
| 检查维度 5 | 「深化：协议规范切块策略：RTOS 网络崩溃 R05…」核对：元数据完整 | 是否满足「元数据完整」 | 命令 `python3 tools/chunk_spec.py rfc7252.txt… | 通过 / 需复核（D10-deepen-001） |

## 资源与成本口径（D10-deepen-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 547 token / 输出约 347 token | 按示例单价折算 USD 0.00058；种子 227 示例：帧长 115 B、CRC16=0xE7F3、RSSI -47 dBm、退避 4 s、输入约 547 token/输出约 347 token（示例单价折算 USD 0.00058） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -47 dBm，帧长 115 B，CRC16=0xE7F3 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-deepen-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D10-deepen-001）

- **误区 1：** 把「按固定字数硬切导致条款断裂」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-deepen-001）。 纠正：表格错位（记录 D10-deepen-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档 的适用版本/章节需与 联网任务 HardFault/竞态/栈溢出 匹配（D10-deepen-001）。 纠正：元数据缺版本无法判断适用性（记录 D10-deepen-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 表格错位，必须保留失败输出与 diff（D10-deepen-001）。 纠正：把旧版 RFC 当现行规范（记录 D10-deepen-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 227 示例：帧长 115 B、CRC16=0xE7F3、RSSI -47 dBm、退避 4 s、输入约 547 token/输出约 347 token（示例单价折算 USD 0.00058） 仅作口径说明，上板需仪器与环境记录（D10-deepen-001）。 纠正：网络回调中阻塞/递归导致栈溢出（记录 D10-deepen-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-deepen-001）。 纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D10-deepen-001）。

## 交付前自查（D10-deepen-001）

- [ ] 块边界与章节一致（D10-deepen-001）
- [ ] 元数据完整（D10-deepen-001）
- [ ] 原文一致率 100%（D10-deepen-001）
- [ ] 召回评估达标（D10-deepen-001）
- [ ] 24 h 压力测试 0 HardFault（D10-deepen-001）
- [ ] 所有任务水线 ≥25%（D10-deepen-001）
- [ ] 已保存 `python3 tools/chunk_spec.py rfc7252.txt --max 600 --meta rfc` 的原始输出、退出码与版本/日期（2026-12-16）（D10-deepen-001）
- [ ] 已核对 ESP-IDF Fatal Errors 文档 的适用版本/章节并标注来源（D10-deepen-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-deepen-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-deepen-001）

## 参考与互链（D10-deepen-001）

- R05 基础页：[r05-001-rag-protocol-spec-chunking.md](r05-001-rag-protocol-spec-chunking.md)
- 同模块关联：[r05-deepen-006-rag-citation-grounding-routing-context.md](r05-deepen-006-rag-citation-grounding-routing-context.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 来源与访问日期（D10-deepen-001）

以下来源用于「深化：协议规范切块策略：RTOS 网络崩溃 R05…」R05 口径核对（记录 D10-deepen-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-001）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-001）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-001）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-001）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-001）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-001）
