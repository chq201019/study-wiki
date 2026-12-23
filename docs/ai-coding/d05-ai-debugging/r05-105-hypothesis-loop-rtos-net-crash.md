---
title: "假设清单与单变量实验：联网任务 HardFault/竞态/栈溢出场景的操作与验收"
description: "联网任务 HardFault/竞态/栈溢出场景下的假设清单与单变量实验：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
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

# 假设清单与单变量实验：联网任务 HardFault/竞态/栈溢出场景的操作与验收

「假设清单与单变量实验：联网任务 HardFault/竞态/栈溢出场景的操作与验收」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-105）。本页按假设清单与单变量实验组织：验收命令为 `idf.py monitor`，通过标准为「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）（补充：见「假设清单与单变量实验：联网任务 HardFault/竞态/栈溢出场景的操作与验收」）。」，核验日期 2026-12-16；算例口径种子 5257 示例：帧长 105 B、CRC16=0xF3B9、RSSI -72 dBm、退避 4 s、输入约 1377 token/输出约 577 token（示例单价折算 USD 0.001105）。

## 事实与参数锚点：假设清单与单变量实验：联网任务…（D05-new-105）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D05-new-105 |
| 主题焦点 | 联网任务 HardFault/竞态/栈溢出场景下的假设清单与单变量实验：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-105 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D05-new-105 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D05-new-105 |
| 主验证命令 | `idf.py monitor` · 记录 D05-new-105 |
| 验收指标 | 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。· 记录 D05-new-105 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D05-new-105 |

## 硬件/网络参数速查：假设清单与单变量实验：联网任务…（D05-new-105）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D05-new-105） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5257 示例：帧长 105 B、CRC16=0xF3B9、RSSI -72 dBm、退避 4 s、输入约 1377 token/输出约 577 token（示例单价折算 USD 0.001105） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-105 的版本、链接与复查周期 |

## 数据与来源事实（D05-new-105）

- **事实 1：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D05-new-105）
- **事实 2：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D05-new-105）
- **事实 3：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D05-new-105）
- **事实 4：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D05-new-105）
- **事实 5：** ESP-IDF 看门狗 TWDT 需显式订阅任务 esp_task_wdt_add，空闲任务默认已订阅；阻塞任务应按时喂狗或调整超时。（D05-new-105）
- **事实 6：** 每次只验证一个可证伪假设，假设写成「如果 X 则观察 Y 应变化为 Z」的形式。（D05-new-105）
- **事实 7：** 实验前先预测结果并记录，避免事后解释；预测错误也是重要证据。（D05-new-105）
- **事实 8：** 优先级按可能性×验证成本排序，先做 5 分钟内可完成的二分实验。（D05-new-105）
- **事实 9：** 连续两次实验不收敛就回到最小复现或补充观测，而不是继续猜。（D05-new-105）
- **事实 10：** 种子 5257 示例：帧长 105 B、CRC16=0xF3B9、RSSI -72 dBm、退避 4 s、输入约 1377 token/输出约 577 token（示例单价折算 USD 0.001105）（D05-new-105）

## 工程场景与边界条件：假设清单与单变量实验：联网任务…（D05-new-105）

「假设清单与单变量实验：联网任务 HardFault/竞态/栈溢出场景的操作与验收」（D05-new-105）不假设读者记住手册细节，先把联网任务 HardFault/竞态/栈溢出的寄存器/协议字段与假设清单与单变量实验的观测点放到同一证据目录。（记录 S5257-3165/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S5257-3165/2）

现场记录要点：ISR 中调用非 FromISR API 或优先级配置错误；填写时附上 D05-new-105 与编号 S5257-3165。围绕 D05-new-105，同时改多个变量导致无法归因；凭直觉直接改代码不记录假设；该条对应记录编号 S5257-3165。在 D05-new-105 的核查（编号 S5257-3165）中，为每个假设设计单变量实验与观测指标（日志/抓包/电流）。

从联网任务 HardFault/竞态/栈溢出的观测点出发，执行实验并记录预测 vs 实际；淘汰被证伪假设；D05-new-105 的复跑结果记入 S5257-3165。执行假设清单与单变量实验时注意：Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D05-new-105）；最终由 D05-new-105 的清单核验（S5257-3165）。本页 D05-new-105 的种子算例（S5257-3165）：帧长 105 B、CRC16=0xF3B9、RSSI -72 dBm、退避 4 s、输入约 1377 token/输出约 577 token（USD 0.001105）。

风险前置检查：网络回调中阻塞/递归导致栈溢出；同时避免 ISR 中调用非 FromISR API 或优先级配置错误（补充：见「假设清单与单变量实验：联网任务 HardFault/竞态/栈溢出场景的操作与验收」）。两项都要写成失败注入或回归用例（补充：见「假设清单与单变量实验：联网任务 HardFault/竞态/栈溢出场景的操作与验收」）。（记录 S5257-3165/3） 验收以「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「假设清单与单变量实验：联网任务 HardFault/竞态/栈溢出场景的操作与验收」）。（记录 S5257-3165/4）

复核清单第 D05-new-105 项：CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D05-new-105）（编号 S5257-3165）。另一条可核验信息：ESP-IDF 看门狗 TWDT 需显式订阅任务 esp_task_wdt_add，空闲任务默认已订阅；阻塞任务应按时喂狗或调整超时。（D05-new-105）；它决定联网任务 HardFault/竞态/栈溢出的排错顺序与回退点（D05-new-105 / S5257-3165）（补充：见「假设清单与单变量实验：联网任务 HardFault/竞态/栈溢出场景的操作与验收」）。检查 D05-new-105 时不要漏掉：实验前先预测结果并记录，避免事后解释；预测错误也是重要证据。（D05-new-105）；把它对应到编号 S5257-3165 的命令输出。对 D05-new-105 的预算口径（S5257-3165）：输入 1377 token、输出 577 token、折算 USD 0.001105；伴随 0xF3B9/105 B/-72 dBm/4 s 的复算参数。

阅读「假设清单与单变量实验：联网任务 HardFault/竞态/栈溢出场景的操作与验收」（D05-new-105）前先确认任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，再按假设清单与单变量实验收集证据并运行 `idf.py monitor`。（记录 S5257-3165/5） 示例值核对行（D05-new-105 / S5257-3165）：105 B、CRC16=0xF3B9、-72 dBm、退避 4 s、token 1377/577、费用 USD 0.001105。本页 D05-new-105 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S5257-3165/6）

工作底稿里应保留这一条：连续两次实验不收敛就回到最小复现或补充观测，而不是继续猜。（D05-new-105）（D05-new-105 / S5257-3165）。从风险控制角度，任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程；在 D05-new-105 中把它写成失败注入或回归用例（S5257-3165）。围绕 D05-new-105，panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs；该条对应记录编号 S5257-3165。

## 关键要点（8 条）（D05-new-105）

1. **范围与完成定义。** 处理「假设清单与单变量实验：联网任务 HardFault/竞态/栈溢出场景的操作与验收」时先固定完成定义：以 `idf.py monitor` 复跑并满足「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。」，改动范围限定在联网任务 HardFault/竞态/栈溢出，不顺手修改无关模块。记录 D05-new-105：对象联网任务 HardFault/竞态/栈溢出，方法假设清单与单变量实验，验收命令 `idf.py monitor`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 hypothesis-loop-rtos-net-crash，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 5257 示例：帧长 105 B、CRC16=0xF3B9、RSSI -72 dBm、退避 4 s、输入约 1377 token/输出约 577 token（示例单价折算 USD 0.001105）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 5257 示例：帧长 105 B、CRC16=0xF3B9、RSSI -72 dBm、退避 4 s、输入约 1377 token/输出约 577 token（示例单价折算 USD 0.001105） 仅用于说明计算口径。核验口径 D05-new-105：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-105：先执行 `idf.py monitor` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-105）：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-new-105）：网络回调中阻塞/递归导致栈溢出；次级风险 ISR 中调用非 FromISR API 或优先级配置错误。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-new-105）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py monitor` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-105）：下次重跑 `idf.py monitor`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-new-105）

以下命令按联网任务 HardFault/竞态/栈溢出与假设清单与单变量实验的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-105）。

```bash
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345
arm-none-eabi-addr2line -pfiaC -e build/app.elf 0x0800abcd
gdb-multiarch -ex 'target remote :3333' -ex 'bt full' build/app.elf
# 假设清单与单变量实验 记录：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5257 示例：帧长 105 B、CRC16=0xF3B9、RSSI -72 dBm、退避 4 s、输入约 1377 token/输出约 577 token（示例单价折算 USD 0.001105）
sha256sum evidence_D05-new-105.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-105）

```text
# 观测点：J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计
# 假设 1：网络回调中阻塞/递归导致栈溢出
# 假设 2：ISR 中调用非 FromISR API 或优先级配置错误
# 预期日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.
# 注入/回退：把任务栈减半 → 采集证据 → 恢复环境
# 判定：24 h 压力测试 0 HardFault
# 方法要点：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；为每个假设设计单变量实验与观测指标（日志/抓包/电流）。
```

## 证据与判定表（D05-new-105）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「假设清单与单变量实验：联网任务 HardFault…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「假设清单与单变量实验：联网任务 HardFault…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「假设清单与单变量实验：联网任务 HardFault…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「假设清单与单变量实验：联网任务 HardFault…」核对：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。| 是否满足「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。」 | 命令 `idf.py monitor` 输出/日志 | 通过 / 需复核（D05-new-105） |
| 检查维度 5 | 「假设清单与单变量实验：联网任务 HardFault…」核对：为每个假设设计单变量实验与观测指标（日志/抓包/电流）。| 是否满足「为每个假设设计单变量实验与观测指标（日志/抓包/电流）。」 | 命令 `idf.py monitor` 输出/日志 | 通过 / 需复核（D05-new-105） |

## 资源与成本口径（D05-new-105）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1377 token / 输出约 577 token | 按示例单价折算 USD 0.001105；种子 5257 示例：帧长 105 B、CRC16=0xF3B9、RSSI -72 dBm、退避 4 s、输入约 1377 token/输出约 577 token（示例单价折算 USD 0.001105） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -72 dBm，帧长 105 B，CRC16=0xF3B9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-105 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D05-new-105）

- **误区 1：** 把「网络回调中阻塞/递归导致栈溢出」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-105）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D05-new-105）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D05-new-105）。纠正：socket 多线程并发读写未加锁（记录 D05-new-105）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 ISR 中调用非 FromISR API 或优先级配置错误，必须保留失败输出与 diff（D05-new-105）。纠正：同时改多个变量导致无法归因；凭直觉直接改代码不记录假设（记录 D05-new-105）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5257 示例：帧长 105 B、CRC16=0xF3B9、RSSI -72 dBm、退避 4 s、输入约 1377 token/输出约 577 token（示例单价折算 USD 0.001105） 仅作口径说明，上板需仪器与环境记录（D05-new-105）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D05-new-105）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-105）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D05-new-105）。

## 交付前自查（D05-new-105）

- [ ] 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。（D05-new-105）
- [ ] 为每个假设设计单变量实验与观测指标（日志/抓包/电流）。（D05-new-105）
- [ ] 执行实验并记录预测 vs 实际；淘汰被证伪假设。（D05-new-105）
- [ ] 收敛到根因后补回归用例，并更新排查手册。（D05-new-105）
- [ ] 24 h 压力测试 0 HardFault（D05-new-105）
- [ ] 所有任务水线 ≥25%（D05-new-105）
- [ ] 已保存 `idf.py monitor` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-105）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D05-new-105）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-105）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-105）

## 相关条目（D05-new-105）

- 同模块关联：[r05-057-instrument-capture-lwip-tcp.md](r05-057-instrument-capture-lwip-tcp.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-new-105）

以下来源用于「假设清单与单变量实验：联网任务 HardFault/竞态…」 口径核对（记录 D05-new-105），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-105）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-105）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-105）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-105）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-105）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-105）

---

**上一篇**：[联网任务 HardFault/竞态/栈溢出：Git Bisect 二分定位排错手册](./r05-104-git-bisect-rtos-net-crash.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——联网任务 HardFault/竞态/栈溢出×调试上下文打包与脱敏](./r05-106-context-pack-rtos-net-crash.md)
