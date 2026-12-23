---
title: "深化：RTOS 网络崩溃项目联网状态机收敛与超时审查指南——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d07-ai-code-review/r05-010-review-state-machine.md"
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# RTOS 网络崩溃项目联网状态机收敛与超时审查指南——团队席位、成本与退出迁移

「深化：RTOS 网络崩溃项目联网状态机收敛与超时审查指南——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-deepen-010）。本页按团队席位、成本与退出迁移组织：验收命令为 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'`，通过标准为「状态迁移表 100% 覆盖」，核验日期 2026-12-16；算例口径种子 8046 示例：帧长 14 B、CRC16=0xB90E、RSSI -56 dBm、退避 2 s、输入约 1366 token/输出约 486 token（示例单价折算 USD 0.000993）。

## 场景锚点与输入事实：深化：RTOS 网络崩溃项目联网状态机收…（D07-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D07-deepen-010 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」补充联网任务 HardFault/竞态/栈溢出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D07-deepen-010 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D07-deepen-010 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D07-deepen-010 |
| 主验证命令 | `idf.py -p /dev/ttyUSB0 monitor \| grep -E 'state\|STATE'` · 记录 D07-deepen-010 |
| 验收指标 | 状态迁移表 100% 覆盖 · 记录 D07-deepen-010 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D07-deepen-010 |

## 关键字段与命令速查表：深化：RTOS 网络崩溃项目联网状态机收敛与…（D07-deepen-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D07-deepen-010） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8046 示例：帧长 14 B、CRC16=0xB90E、RSSI -56 dBm、退避 2 s、输入约 1366 token/输出约 486 token（示例单价折算 USD 0.000993） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-deepen-010 的版本、链接与复查周期 |

## 本页事实清单（D07-deepen-010）

- **事实 1：** 列出每个状态的进入/退出动作、事件与超时（连接超时 10 s、重连退避、心跳超时）。（D07-deepen-010）
- **事实 2：** 非法/迟到事件（如旧连接的断开事件）必须被忽略或按连接代次丢弃。（D07-deepen-010）
- **事实 3：** 状态迁移集中在一处并有日志与断言，禁止多个回调直接改状态变量。（D07-deepen-010）
- **事实 4：** 重试次数有上限，连续失败进入 FAILED/COOLDOWN，避免无限重连耗电。（D07-deepen-010）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D07-deepen-010）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D07-deepen-010）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D07-deepen-010）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D07-deepen-010）
- **事实 9：** 审查联网状态机的所有转移、超时与重入，确保不出现悬挂/乒乓状态：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D07-deepen-010）
- **事实 10：** 种子 8046 示例：帧长 14 B、CRC16=0xB90E、RSSI -56 dBm、退避 2 s、输入约 1366 token/输出约 486 token（示例单价折算 USD 0.000993）（D07-deepen-010）

## 工程场景与边界条件：深化：RTOS 网络崩溃项目联网状态机收…（D07-deepen-010）

页面 D07-deepen-010 面向需要交付结果的读者：核心是联网任务 HardFault/竞态/栈溢出的团队席位、成本与退出迁移，参数按任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 核对，种子 8046 示例：帧长 14 B、CRC16=0xB90E、RSSI -56 dBm、退避 2 s、输入约 1366 token/输出约 486 token（示例单价折算 USD 0.000993）。（记录 S8046-3235/1） 事实依据来自 ESP-IDF Fatal Errors 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…。（记录 S8046-3235/2）

记录 D07-deepen-010 的关键前提：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程；对应 S8046-3235 的证据文件。对 D07-deepen-010 的验收而言，panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs；核对通过后登记 S8046-3235。记录 D07-deepen-010 的关键前提：典型故障现象：HardFault 随机出现（网络负载高时）；对应 S8046-3235 的证据文件。

从风险控制角度，典型故障现象：任务卡死但看门狗未触发；在 D07-deepen-010 中把它写成失败注入或回归用例（S8046-3235）。把上述事实落到联网任务 HardFault/竞态/栈溢出场景：日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.，最终以 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 输出复核（D07-deepen-010 / S8046-3235）。示例值核对行（D07-deepen-010 / S8046-3235）：14 B、CRC16=0xB90E、-56 dBm、退避 2 s、token 1366/486、费用 USD 0.000993。

操作时先读 ESP-IDF Fatal Errors 文档的版本与章节，再对照本地 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 输出；若结果不符，回到 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 检查配置差异（补充：见「深化：RTOS 网络崩溃项目联网状态机收敛与超时审查指南——团队席位、成本与退出迁移」）。（记录 S8046-3235/3） 记录 D07-deepen-010 的下一步：按 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 复跑并保存输出；若仍失败，把旧连接断开事件把新连接状态打回 DISCONNECTED 写成最小反例。（记录 S8046-3235/4）

在 D07-deepen-010 的核查（编号 S8046-3235）中，日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260。面向联网任务 HardFault/竞态/栈溢出，状态变量被多任务非原子写；若偏差超阈值，按 D07-deepen-010 的步骤回退（S8046-3235）。复核清单第 D07-deepen-010 项：休眠唤醒后状态机残留旧定时器（编号 S8046-3235）。本页 S8046-3235 复算样例：0xB90E（CRC16）、14 B 载荷、-56 dBm、2 s、1366/486 token、USD 0.000993，记录于 D07-deepen-010。

对「深化：RTOS 网络崩溃项目联网状态机收敛与超时审查指南——团队席位、成本与退出迁移」而言（D07-deepen-010），最省时间的顺序是先核对任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，再按团队席位、成本与退出迁移执行并保留 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 的原始输出。（记录 S8046-3235/5） 本页 S8046-3235 复算样例：0xB90E（CRC16）、14 B 载荷、-56 dBm、2 s、1366/486 token、USD 0.000993，记录于 D07-deepen-010。记录 D07-deepen-010 的下一步：按 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 复跑并保存输出；若仍失败，把旧连接断开事件把新连接状态打回 DISCONNECTED 写成最小反例。（记录 S8046-3235/6）

对 D07-deepen-010 而言，画出状态迁移表并对照代码逐条核对，这是后续判定与回归的依据（S8046-3235）。结合团队席位、成本与退出迁移，检查所有定时器在状态退出时是否取消；若与预期不符，按 S8046-3235 回到原始证据定位（D07-deepen-010）。现场记录要点：非法/迟到事件（如旧连接的断开事件）必须被忽略或按连接代次丢弃。（D07-deepen-010）；填写时附上 D07-deepen-010 与编号 S8046-3235。

## 关键要点（8 条）（D07-deepen-010）

1. **范围与完成定义。** 处理「深化：RTOS 网络崩溃项目联网状态机收敛与超时审查指南——团队席位、成本与退出迁移」时先固定完成定义：以 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 复跑并满足「状态迁移表 100% 覆盖」，改动范围限定在联网任务 HardFault/竞态/栈溢出，不顺手修改无关模块。记录 D07-deepen-010：对象联网任务 HardFault/竞态/栈溢出，方法团队席位、成本与退出迁移，验收命令 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Fatal Errors 文档，噪声日志先裁剪并保留行号。本页输入标识 review-state-machine-team-seat，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 8046 示例：帧长 14 B、CRC16=0xB90E、RSSI -56 dBm、退避 2 s、输入约 1366 token/输出约 486 token（示例单价折算 USD 0.000993）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8046 示例：帧长 14 B、CRC16=0xB90E、RSSI -56 dBm、退避 2 s、输入约 1366 token/输出约 486 token（示例单价折算 USD 0.000993） 仅用于说明计算口径。核验口径 D07-deepen-010：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D07-deepen-010：先执行 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D07-deepen-010）：状态迁移表 100% 覆盖；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D07-deepen-010）：旧连接断开事件把新连接状态打回 DISCONNECTED；次级风险状态变量被多任务非原子写。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D07-deepen-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D07-deepen-010）：下次重跑 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'`，更新来源日期与遗留项清单。

## 可执行示例与模板（D07-deepen-010）

以下命令按联网任务 HardFault/竞态/栈溢出与团队席位、成本与退出迁移的路径改写后执行，输出与版本需保存到证据目录（记录 D07-deepen-010）（补充：见「深化：RTOS 网络崩溃项目联网状态机收敛与超时审查指南——团队席位、成本与退出迁移」）。

```bash
idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'
grep -n 'switch.*state\|enum.*state' src/*.c
tcpdump -i any -nn 'tcp port 1883' -w state.pcap
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 8046 示例：帧长 14 B、CRC16=0xB90E、RSSI -56 dBm、退避 2 s、输入约 1366 token/输出约 486 token（示例单价折算 USD 0.000993）
sha256sum evidence_D07-deepen-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-deepen-010）

```json
{
  "topic": "review-state-machine",
  "domain": "rtos-net-crash",
  "steps": [
    "画出状态迁移表并对照代码逐条核对。",
    "注入乱序事件/超时/重复事件测试。"
  ],
  "checks": [
    "状态迁移表 100% 覆盖",
    "乱序/重复事件测试通过",
    "每状态均有超时与日志"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D07-deepen-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：RTOS 网络崩溃项目联网状态机收敛与超时审查…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「深化：RTOS 网络崩溃项目联网状态机收敛与超时审查…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「深化：RTOS 网络崩溃项目联网状态机收敛与超时审查…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「深化：RTOS 网络崩溃项目联网状态机收敛与超时审查…」核对：状态迁移表 100% 覆盖 | 是否满足「状态迁移表 100% 覆盖」 | 命令 `idf.py -p /dev/ttyUSB0 monitor \| grep -E… | 通过 / 需复核（D07-deepen-010） |
| 检查维度 5 | 「深化：RTOS 网络崩溃项目联网状态机收敛与超时审查…」核对：乱序/重复事件测试通过 | 是否满足「乱序/重复事件测试通过」 | 命令 `idf.py -p /dev/ttyUSB0 monitor \| grep -E… | 通过 / 需复核（D07-deepen-010） |

## 资源与成本口径（D07-deepen-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1366 token / 输出约 486 token | 按示例单价折算 USD 0.000993；种子 8046 示例：帧长 14 B、CRC16=0xB90E、RSSI -56 dBm、退避 2 s、输入约 1366 token/输出约 486 token（示例单价折算 USD 0.000993） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -56 dBm，帧长 14 B，CRC16=0xB90E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-deepen-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D07-deepen-010）

- **误区 1：** 把「旧连接断开事件把新连接状态打回 DISCONNECTED」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-deepen-010）。纠正：状态变量被多任务非原子写（记录 D07-deepen-010）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D07-deepen-010）。纠正：无超时导致永远 CONNECTING（记录 D07-deepen-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖状态变量被多任务非原子写，必须保留失败输出与 diff（D07-deepen-010）。纠正：休眠唤醒后状态机残留旧定时器（记录 D07-deepen-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8046 示例：帧长 14 B、CRC16=0xB90E、RSSI -56 dBm、退避 2 s、输入约 1366 token/输出约 486 token（示例单价折算 USD 0.000993） 仅作口径说明，上板需仪器与环境记录（D07-deepen-010）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D07-deepen-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-deepen-010）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D07-deepen-010）。

## 放行检查（D07-deepen-010）

- [ ] 状态迁移表 100% 覆盖（D07-deepen-010）
- [ ] 乱序/重复事件测试通过（D07-deepen-010）
- [ ] 每状态均有超时与日志（D07-deepen-010）
- [ ] 休眠/唤醒状态确定（D07-deepen-010）
- [ ] 24 h 压力测试 0 HardFault（D07-deepen-010）
- [ ] 所有任务水线 ≥25%（D07-deepen-010）
- [ ] 已保存 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 的原始输出、退出码与版本/日期（2026-12-16）（D07-deepen-010）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D07-deepen-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-deepen-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-deepen-010）

## 相关条目（D07-deepen-010）

- 基础页：[r05-010-review-state-machine.md](r05-010-review-state-machine.md)
- 同模块关联：[r05-deepen-008-review-ota-signature-mcp-perm.md](r05-deepen-008-review-ota-signature-mcp-perm.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与访问日期（D07-deepen-010）

以下来源用于「深化：RTOS 网络崩溃项目联网状态机收敛与超时审查指南——团队…」 口径核对（记录 D07-deepen-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-010）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-010）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-010）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-010）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-010）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-010）

---

**上一篇**：[专题：中断/DMA/共享缓冲竞态审查（以太网 PHY）——模型路由、上下文窗口与长](./r05-deepen-009-review-isr-dma-race-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-001-diff-checklist](./r06-001-diff-checklist.md)
