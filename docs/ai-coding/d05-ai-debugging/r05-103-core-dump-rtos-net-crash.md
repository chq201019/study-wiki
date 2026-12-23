---
title: "联网任务 HardFault/竞态/栈溢出的Core Dump 与回溯分析：AI 辅助调试实战"
description: "联网任务 HardFault/竞态/栈溢出场景下的Core Dump 与回溯分析：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# 联网任务 HardFault/竞态/栈溢出的Core Dump 与回溯分析：AI 辅助调试实战

「联网任务 HardFault/竞态/栈溢出的Core Dump 与回溯分析：AI 辅助调试实战」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-103）。本页按 Core Dump 与回溯分析组织：验收命令为 `idf.py monitor`，通过标准为「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「联网任务 HardFault/竞态/栈溢出的Core Dump 与回溯分析：AI 辅助调试实战」）。」，核验日期 2026-12-16；算例口径种子 5063 示例：帧长 31 B、CRC16=0xBB97、RSSI -43 dBm、退避 8 s、输入约 1183 token/输出约 383 token（示例单价折算 USD 0.000814）。

## 场景事实卡：联网任务 HardFault/竞态…（D05-new-103）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D05-new-103 |
| 主题焦点 | 联网任务 HardFault/竞态/栈溢出场景下的Core Dump 与回溯分析：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-103 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D05-new-103 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D05-new-103 |
| 主验证命令 | `idf.py monitor` · 记录 D05-new-103 |
| 验收指标 | 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。· 记录 D05-new-103 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D05-new-103 |

## 故障现象与参数对照：联网任务 HardFault/竞态…（D05-new-103）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D05-new-103） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5063 示例：帧长 31 B、CRC16=0xBB97、RSSI -43 dBm、退避 8 s、输入约 1183 token/输出约 383 token（示例单价折算 USD 0.000814） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-103 的版本、链接与复查周期 |

## 本页事实清单（D05-new-103）

- **事实 1：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D05-new-103）
- **事实 2：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D05-new-103）
- **事实 3：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D05-new-103）
- **事实 4：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D05-new-103）
- **事实 5：** ESP-IDF 看门狗 TWDT 需显式订阅任务 esp_task_wdt_add，空闲任务默认已订阅；阻塞任务应按时喂狗或调整超时。（D05-new-103）
- **事实 6：** ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-new-103）
- **事实 7：** espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-new-103）
- **事实 8：** Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-new-103）
- **事实 9：** addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-new-103）
- **事实 10：** 种子 5063 示例：帧长 31 B、CRC16=0xBB97、RSSI -43 dBm、退避 8 s、输入约 1183 token/输出约 383 token（示例单价折算 USD 0.000814）（D05-new-103）

## 对象拆解与边界：联网任务 HardFault/竞态…（D05-new-103）

把「联网任务 HardFault/竞态/栈溢出的Core Dump 与回溯分析：AI 辅助调试实战」当作一次可复跑的小工程（D05-new-103）：对象联网任务 HardFault/竞态/栈溢出，关键约束任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，并用 Core Dump 与回溯分析固定变量（补充：见「联网任务 HardFault/竞态/栈溢出的Core Dump 与回溯分析：AI 辅助调试实战」）。（记录 S5063-1904/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF Fatal Errors 文档的版本与访问日期。（记录 S5063-1904/2）

把以下内容写入 D05-new-103 的复现记录：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（S5063-1904）。现场核对项（D05-new-103）：确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯，同时保留 S5063-1904 的原始输出。具体到 D05-new-103：修复后用同一压力用例回归并确认不再产生新的 coredump。

从联网任务 HardFault/竞态/栈溢出的观测点出发，Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D05-new-103）；D05-new-103 的复跑结果记入 S5063-1904。从风险控制角度，CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D05-new-103）；在 D05-new-103 中把它写成失败注入或回归用例（S5063-1904）。记录 D05-new-103/S5063-1904 的示例参数：31 B 帧、0xBB97 校验、-43 dBm、8 s 退避、1183/383 token（USD 0.000814）。

事实依据来自 ESP-IDF Fatal Errors 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…（补充：见「联网任务 HardFault/竞态/栈溢出的Core Dump 与回溯分析：AI 辅助调试实战」）。（记录 S5063-1904/3） 本页 D05-new-103 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S5063-1904/4）

把以下内容写入 D05-new-103 的复现记录：ESP-IDF 看门狗 TWDT 需显式订阅任务 esp_task_wdt_add，空闲任务默认已订阅；阻塞任务应按时喂狗或调整超时。（D05-new-103）（S5063-1904）。面向联网任务 HardFault/竞态/栈溢出的交叉验证：espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-new-103），与 S5063-1904 对应的日志/抓包时间窗一并归档（D05-new-103）。将 addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-new-103） 列为 D05-new-103 的必填证据（编号 S5063-1904）。本页 S5063-1904 复算样例：0xBB97（CRC16）、31 B 载荷、-43 dBm、8 s、1183/383 token、USD 0.000814，记录于 D05-new-103。

把「联网任务 HardFault/竞态/栈溢出的Core Dump 与回溯分析：AI 辅助调试实战」当作一次可复跑的小工程（D05-new-103）：对象联网任务 HardFault/竞态/栈溢出，关键约束任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，并用 Core Dump 与回溯分析固定变量（补充：见「联网任务 HardFault/竞态/栈溢出的Core Dump 与回溯分析：AI 辅助调试实战」）。（记录 S5063-1904/5） 编号 S5063-1904（D05-new-103）的算例条件：CRC16=0xBB97，帧长 31 B，信号 -43 dBm，重试退避 8 s，预算 1183+383 token（USD 0.000814）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「联网任务 HardFault/竞态/栈溢出的Core Dump 与回溯分析：AI 辅助调试实战」）。（记录 S5063-1904/6）

本页证据要求写明：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程，并据此记录 S5063-1904。执行 Core Dump 与回溯分析时注意：panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs；最终由 D05-new-103 的清单核验（S5063-1904）。在 D05-new-103 的证据表中补一行：典型故障现象：HardFault 随机出现（网络负载高时）（编号 S5063-1904）。

## 核心操作要点（8 条）（D05-new-103）

1. **范围与完成定义。** 「联网任务 HardFault/竞态/栈溢出的Core Dump 与回溯分析：AI 辅助调试实战」的第一约束是边界：对象联网任务 HardFault/竞态/栈溢出，方法 Core Dump 与回溯分析，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-103：对象联网任务 HardFault/竞态/栈溢出，方法 Core Dump 与回溯分析，验收命令 `idf.py monitor`。
2. **输入证据与上下文。** 把 ESP-IDF Fatal Errors 文档的适用版本、章节与本地 `idf.py monitor` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 core-dump-rtos-net-crash，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 5063 示例：帧长 31 B、CRC16=0xBB97、RSSI -43 dBm、退避 8 s、输入约 1183 token/输出约 383 token（示例单价折算 USD 0.000814）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Fatal Errors 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-new-103：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py monitor` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-new-103：先执行 `idf.py monitor` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。与异常路径；保留 `idf.py monitor` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-new-103）：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-new-103）：网络回调中阻塞/递归导致栈溢出；次级风险 ISR 中调用非 FromISR API 或优先级配置错误。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 5063 示例：帧长 31 B、CRC16=0xBB97、RSSI -43 dBm、退避 8 s、输入约 1183 token/输出约 383 token（示例单价折算 USD 0.000814） 记录。边界记录（D05-new-103）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py monitor` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-103）：下次重跑 `idf.py monitor`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-new-103）

以下命令按联网任务 HardFault/竞态/栈溢出与 Core Dump 与回溯分析的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-103）（补充：见「联网任务 HardFault/竞态/栈溢出的Core Dump 与回溯分析：AI 辅助调试实战」）。

```bash
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345
arm-none-eabi-addr2line -pfiaC -e build/app.elf 0x0800abcd
gdb-multiarch -ex 'target remote :3333' -ex 'bt full' build/app.elf
# Core Dump 与回溯分析 记录：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5063 示例：帧长 31 B、CRC16=0xBB97、RSSI -43 dBm、退避 8 s、输入约 1183 token/输出约 383 token（示例单价折算 USD 0.000814）
sha256sum evidence_D05-new-103.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-103）

```text
# 观测点：J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计
# 假设 1：网络回调中阻塞/递归导致栈溢出
# 假设 2：ISR 中调用非 FromISR API 或优先级配置错误
# 预期日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.
# 注入/回退：把任务栈减半 → 采集证据 → 恢复环境
# 判定：24 h 压力测试 0 HardFault
# 方法要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。
```

## 判定矩阵与证据（D05-new-103）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「联网任务 HardFault/竞态/栈溢出的Core…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「联网任务 HardFault/竞态/栈溢出的Core…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「联网任务 HardFault/竞态/栈溢出的Core…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「联网任务 HardFault/竞态/栈溢出的Core…」核对：复现故障并保存完整日志与 coredump（flash 读取或… | 是否满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）… | 命令 `idf.py monitor` 输出/日志 | 通过 / 需复核（D05-new-103） |
| 检查维度 5 | 「联网任务 HardFault/竞态/栈溢出的Core…」核对：确认 ELF 与固件版本哈希一致，运行 espcoredump… | 是否满足「确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。」 | 命令 `idf.py monitor` 输出/日志 | 通过 / 需复核（D05-new-103） |

## 资源与成本口径（D05-new-103）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1183 token / 输出约 383 token | 按示例单价折算 USD 0.000814；种子 5063 示例：帧长 31 B、CRC16=0xBB97、RSSI -43 dBm、退避 8 s、输入约 1183 token/输出约 383 token（示例单价折算 USD 0.000814） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -43 dBm，帧长 31 B，CRC16=0xBB97 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-103 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-new-103）

- **误区 1：** 把「网络回调中阻塞/递归导致栈溢出」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-103）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D05-new-103）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D05-new-103）。纠正：socket 多线程并发读写未加锁（记录 D05-new-103）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 ISR 中调用非 FromISR API 或优先级配置错误，必须保留失败输出与 diff（D05-new-103）。纠正：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（记录 D05-new-103）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5063 示例：帧长 31 B、CRC16=0xBB97、RSSI -43 dBm、退避 8 s、输入约 1183 token/输出约 383 token（示例单价折算 USD 0.000814） 仅作口径说明，上板需仪器与环境记录（D05-new-103）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D05-new-103）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-103）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D05-new-103）。

## 验收检查清单（D05-new-103）

- [ ] 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。（D05-new-103）
- [ ] 确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。（D05-new-103）
- [ ] 检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问。（D05-new-103）
- [ ] 修复后用同一压力用例回归并确认不再产生新的 coredump。（D05-new-103）
- [ ] 24 h 压力测试 0 HardFault（D05-new-103）
- [ ] 所有任务水线 ≥25%（D05-new-103）
- [ ] 已保存 `idf.py monitor` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-103）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D05-new-103）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-103）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-103）

## 关联阅读（D05-new-103）

- 同模块关联：[r05-051-min-repro-lwip-tcp.md](r05-051-min-repro-lwip-tcp.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-103）

以下来源用于「联网任务 HardFault/竞态/栈溢出的Core Dump…」 口径核对（记录 D05-new-103），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-103）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-103）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-103）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-103）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-103）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-103）

---

**上一篇**：[面向RTOS 网络崩溃的日志分级与断点调试全流程](./r05-102-logs-breakpoints-rtos-net-crash.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[联网任务 HardFault/竞态/栈溢出：Git Bisect 二分定位排错手册](./r05-104-git-bisect-rtos-net-crash.md)
