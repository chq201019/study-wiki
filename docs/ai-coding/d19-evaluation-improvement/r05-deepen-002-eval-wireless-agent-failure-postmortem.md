---
title: "深化：联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测——失败案例复盘"
description: "失败案例复盘：围绕「联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r05-002-eval-wireless-agent.md"
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测——失败案例复盘

「深化：联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测——失败案例复盘」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-deepen-002）。本页按失败案例复盘组织：验收命令为 `python3 tools/eval_agent.py --suite env_tasks/wifi.json --max-…`，通过标准为「指标与轨迹完整」，核验日期 2026-12-16；算例口径种子 9405 示例：帧长 53 B、CRC16=0xBBAD、RSSI -40 dBm、退避 1 s、输入约 1325 token/输出约 405 token（示例单价折算 USD 0.000883）。

## 本页信息卡：深化：联网任务 HardFault/竞态…（D19-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D19-deepen-002 |
| 主题焦点 | 失败案例复盘：围绕「联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-002 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D19-deepen-002 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D19-deepen-002 |
| 主验证命令 | `python3 tools/eval_agent.py --suite env_tasks/wifi.json --max-…` · 记录 D19-deepen-002 |
| 验收指标 | 指标与轨迹完整 · 记录 D19-deepen-002 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D19-deepen-002 |

## 现场速查卡：深化：联网任务 HardFault/竞态…（D19-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D19-deepen-002） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9405 示例：帧长 53 B、CRC16=0xBBAD、RSSI -40 dBm、退避 1 s、输入约 1325 token/输出约 405 token（示例单价折算 USD 0.000883） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-deepen-002 的版本、链接与复查周期 |

## 具体事实（10 项）（D19-deepen-002）

- **事实 1：** 指标：根因定位准确率、首次修复成功率、平均轮次/耗时、是否引用正确证据、是否越权操作。（D19-deepen-002）
- **事实 2：** 任务在隔离环境执行，隐藏标准答案，记录完整轨迹与命令。（D19-deepen-002）
- **事实 3：** 成功定义需实际复跑：修复后测试由失败变通过且回归不退化。（D19-deepen-002）
- **事实 4：** 人工抽检 ≥20% 轨迹确认无造假/越权。（D19-deepen-002）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D19-deepen-002）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D19-deepen-002）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D19-deepen-002）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D19-deepen-002）
- **事实 9：** 评测 AI 代理在 Wi-Fi/BLE 排错任务上的诊断与修复成功率：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D19-deepen-002）
- **事实 10：** 种子 9405 示例：帧长 53 B、CRC16=0xBBAD、RSSI -40 dBm、退避 1 s、输入约 1325 token/输出约 405 token（示例单价折算 USD 0.000883）（D19-deepen-002）

## 场景拆解与工程边界：深化：联网任务 HardFault/竞态…（D19-deepen-002）

围绕「深化：联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测——失败案例复盘」（记录 D19-deepen-002），工程对象是联网任务 HardFault/竞态/栈溢出，本轮用失败案例复盘把现象、证据与验收拆成可复跑步骤，种子 9405 示例：帧长 53 B、CRC16=0xBBAD、RSSI -40 dBm、退避 1 s、输入约 1325 token/输出约 405 token（示例单价折算 USD 0.000883）。（记录 S9405-8233/1） 事实依据来自 ESP-IDF Fatal Errors 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…。（记录 S9405-8233/2）

对 D19-deepen-002 而言，日志样例：Core 0 register dump: PC : 0x42012345 PS : 0x00060033，这是后续判定与回归的依据（S9405-8233）。具体到 D19-deepen-002：跑代理并记录轨迹/token/耗时。本页证据要求写明：任务在隔离环境执行，隐藏标准答案，记录完整轨迹与命令。（D19-deepen-002），并据此记录 S9405-8233。

把上述事实落到联网任务 HardFault/竞态/栈溢出场景：成功定义需实际复跑：修复后测试由失败变通过且回归不退化。（D19-deepen-002），最终以 `python3 tools/eval_agent.py --suite env_tasks/wifi.json --max-…` 输出复核（D19-deepen-002 / S9405-8233）。另一条可核验信息：Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D19-deepen-002）；它决定联网任务 HardFault/竞态/栈溢出的排错顺序与回退点（D19-deepen-002 / S9405-8233）（补充：见「深化：联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测——失败案例复盘」）。记录 D19-deepen-002/S9405-8233 的示例参数：53 B 帧、0xBBAD 校验、-40 dBm、1 s 退避、1325/405 token（USD 0.000883）。

关键参数包括任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，寄存器/协议字段涉及 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「深化：联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测——失败案例复盘」）。（记录 S9405-8233/3） 最终交付包含：证据包、命令记录、种子 9405 示例：帧长 53 B、CRC16=0xBBAD、RSSI -40 dBm、退避 1 s、输入约 1325 token/输出约 405 token（示例单价折算 USD 0.000883） 的预算说明、风险清单与验收签字。（记录 S9405-8233/4）

围绕 D19-deepen-002，CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D19-deepen-002）；该条对应记录编号 S9405-8233。结合联网任务 HardFault/竞态/栈溢出的现场条件，评测 AI 代理在 Wi-Fi/BLE 排错任务上的诊断与修复成功率：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D19-deepen-002）；在 D19-deepen-002 中以 `python3 tools/eval_agent.py --suite env_tasks/wifi.json --max-…` 复验并登记 S9405-8233。把以下内容写入 D19-deepen-002 的复现记录：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程（S9405-8233）。示例值核对行（D19-deepen-002 / S9405-8233）：53 B、CRC16=0xBBAD、-40 dBm、退避 1 s、token 1325/405、费用 USD 0.000883。

对「深化：联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测——失败案例复盘」而言（D19-deepen-002），最省时间的顺序是先核对任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，再按失败案例复盘执行并保留 `python3 tools/eval_agent.py --suite env_tasks/wifi.json --max-…` 的原始输出。（记录 S9405-8233/5） 本页 D19-deepen-002 的种子算例（S9405-8233）：帧长 53 B、CRC16=0xBBAD、RSSI -40 dBm、退避 1 s、输入约 1325 token/输出约 405 token（USD 0.000883）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测——失败案例复盘」）。（记录 S9405-8233/6）

围绕 D19-deepen-002，panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs；该条对应记录编号 S9405-8233。面向联网任务 HardFault/竞态/栈溢出的交叉验证：典型故障现象：HardFault 随机出现（网络负载高时），与 S9405-8233 对应的日志/抓包时间窗一并归档（D19-deepen-002）。本页证据要求写明：典型故障现象：栈溢出覆盖相邻任务，并据此记录 S9405-8233。

## 落地步骤要点（8 条）（D19-deepen-002）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/eval_agent.py --suite env_tasks/wifi.json --max-…` 的退出码/摘要，再决定是否修改配置或代码。记录 D19-deepen-002：对象联网任务 HardFault/竞态/栈溢出，方法失败案例复盘，验收命令 `python3 tools/eval_agent.py --suite env_tasks/wifi.json --max-…`。
2. **输入证据与上下文。** 把 ESP-IDF Fatal Errors 文档的适用版本、章节与本地 `python3 tools/eval_agent.py --suite env_tasks/wifi.json --max-…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 eval-wireless-agent-failure-postmortem，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 9405 示例：帧长 53 B、CRC16=0xBBAD、RSSI -40 dBm、退避 1 s、输入约 1325 token/输出约 405 token（示例单价折算 USD 0.000883）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Fatal Errors 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D19-deepen-002：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D19-deepen-002：先执行 `python3 tools/eval_agent.py --suite env_tasks/wifi.json --max-…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D19-deepen-002）：指标与轨迹完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D19-deepen-002）：只看最终答案不看轨迹；次级风险评分标准不可复现。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 9405 示例：帧长 53 B、CRC16=0xBBAD、RSSI -40 dBm、退避 1 s、输入约 1325 token/输出约 405 token（示例单价折算 USD 0.000883） 记录。边界记录（D19-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D19-deepen-002）：下次重跑 `python3 tools/eval_agent.py --suite env_tasks/wifi.json --max-…`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D19-deepen-002）

以下命令按联网任务 HardFault/竞态/栈溢出与失败案例复盘的路径改写后执行，输出与版本需保存到证据目录（记录 D19-deepen-002）（补充：见「深化：联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测——失败案例复盘」）。

```bash
python3 tools/eval_agent.py --suite env_tasks/wifi.json --max-steps 20
python3 tools/trace_audit.py runs/ --sample 0.2
pytest -q  # 任务修复后由 harness 执行
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 9405 示例：帧长 53 B、CRC16=0xBBAD、RSSI -40 dBm、退避 1 s、输入约 1325 token/输出约 405 token（示例单价折算 USD 0.000883）
sha256sum evidence_D19-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-deepen-002）

```json
{
  "topic": "eval-wireless-agent",
  "domain": "rtos-net-crash",
  "steps": [
    "准备沙箱任务与基线环境。",
    "跑代理并记录轨迹/token/耗时。"
  ],
  "checks": [
    "指标与轨迹完整",
    "复跑验收修复",
    "人工抽检记录"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D19-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：联网任务 HardFault/竞态…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「深化：联网任务 HardFault/竞态…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「深化：联网任务 HardFault/竞态…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「深化：联网任务 HardFault/竞态…」核对：指标与轨迹完整 | 是否满足「指标与轨迹完整」 | 命令 `python3 tools/eval_agent.py --suite… | 通过 / 需复核（D19-deepen-002） |
| 检查维度 5 | 「深化：联网任务 HardFault/竞态…」核对：复跑验收修复 | 是否满足「复跑验收修复」 | 命令 `python3 tools/eval_agent.py --suite… | 通过 / 需复核（D19-deepen-002） |

## 预算与权限边界表（D19-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1325 token / 输出约 405 token | 按示例单价折算 USD 0.000883；种子 9405 示例：帧长 53 B、CRC16=0xBBAD、RSSI -40 dBm、退避 1 s、输入约 1325 token/输出约 405 token（示例单价折算 USD 0.000883） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -40 dBm，帧长 53 B，CRC16=0xBBAD | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D19-deepen-002）

- **误区 1：** 把「只看最终答案不看轨迹」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-deepen-002）。纠正：评分标准不可复现（记录 D19-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D19-deepen-002）。纠正：未检查越权/泄露（记录 D19-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖评分标准不可复现，必须保留失败输出与 diff（D19-deepen-002）。纠正：任务环境泄漏答案（记录 D19-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9405 示例：帧长 53 B、CRC16=0xBBAD、RSSI -40 dBm、退避 1 s、输入约 1325 token/输出约 405 token（示例单价折算 USD 0.000883） 仅作口径说明，上板需仪器与环境记录（D19-deepen-002）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D19-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-deepen-002）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D19-deepen-002）。

## 交付前自查（D19-deepen-002）

- [ ] 指标与轨迹完整（D19-deepen-002）
- [ ] 复跑验收修复（D19-deepen-002）
- [ ] 人工抽检记录（D19-deepen-002）
- [ ] 失败归因明确（D19-deepen-002）
- [ ] 24 h 压力测试 0 HardFault（D19-deepen-002）
- [ ] 所有任务水线 ≥25%（D19-deepen-002）
- [ ] 已保存 `python3 tools/eval_agent.py --suite env_tasks/wifi.json --max-…` 的原始输出、退出码与版本/日期（2026-12-16…（D19-deepen-002）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D19-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-deepen-002）

## 延伸阅读（D19-deepen-002）

- 基础页：[r05-002-eval-wireless-agent.md](r05-002-eval-wireless-agent.md)
- 同模块关联：[r05-deepen-009-eval-labeling-routing-context.md](r05-deepen-009-eval-labeling-routing-context.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与访问日期（D19-deepen-002）

以下来源用于「深化：联网任务 HardFault/竞态…」 口径核对（记录 D19-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：联网任务 HardFault/竞态/栈溢出场景下的无线调试代理评测——失败案例复盘」）。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-002）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-002）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-002）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-002）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-002）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-002）

---

**上一篇**：[评测集设计：以太网 PHY 实战——跨工具同任务对照](./r05-deepen-001-eval-set-design-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[抓包分析准确率评测——面向BLE GATT的操作与验收——弱网与并发压测](./r05-deepen-003-eval-pcap-accuracy-weaknet-stress.md)
