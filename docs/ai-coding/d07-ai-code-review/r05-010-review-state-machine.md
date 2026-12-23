---
title: "RTOS 网络崩溃项目联网状态机收敛与超时审查指南"
description: "审查联网状态机的所有转移、超时与重入，确保不出现悬挂/乒乓状态；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "rtos-net-crash", "topic/rtos"]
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

# RTOS 网络崩溃项目联网状态机收敛与超时审查指南

「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-new-010）。本页按联网状态机收敛与超时审查组织：验收命令为 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'`，通过标准为「状态迁移表 100% 覆盖」，核验日期 2026-12-16；算例口径种子 8033 示例：帧长 121 B、CRC16=0x8B11、RSSI -43 dBm、退避 8 s、输入约 1353 token/输出约 473 token（示例单价折算 USD 0.000973）。

## 对象、参数与验收锚点：RTOS 网络崩溃项目联网状态机收敛与超…（D07-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D07-new-010 |
| 主题焦点 | 审查联网状态机的所有转移、超时与重入，确保不出现悬挂/乒乓状态；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4… · 记录 D07-new-010 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D07-new-010 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D07-new-010 |
| 主验证命令 | `idf.py -p /dev/ttyUSB0 monitor \| grep -E 'state\|STATE'` · 记录 D07-new-010 |
| 验收指标 | 状态迁移表 100% 覆盖 · 记录 D07-new-010 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D07-new-010 |

## 参数、时序与日志速查：RTOS 网络崩溃项目联网状态机收敛与超时审…（D07-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D07-new-010） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8033 示例：帧长 121 B、CRC16=0x8B11、RSSI -43 dBm、退避 8 s、输入约 1353 token/输出约 473 token（示例单价折算 USD 0.000973） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-new-010 的版本、链接与复查周期 |

## 数据与来源事实（D07-new-010）

- **事实 1：** 列出每个状态的进入/退出动作、事件与超时（连接超时 10 s、重连退避、心跳超时）。（D07-new-010）
- **事实 2：** 非法/迟到事件（如旧连接的断开事件）必须被忽略或按连接代次丢弃。（D07-new-010）
- **事实 3：** 状态迁移集中在一处并有日志与断言，禁止多个回调直接改状态变量。（D07-new-010）
- **事实 4：** 重试次数有上限，连续失败进入 FAILED/COOLDOWN，避免无限重连耗电。（D07-new-010）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D07-new-010）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D07-new-010）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D07-new-010）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D07-new-010）
- **事实 9：** 审查联网状态机的所有转移、超时与重入，确保不出现悬挂/乒乓状态：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D07-new-010）
- **事实 10：** 种子 8033 示例：帧长 121 B、CRC16=0x8B11、RSSI -43 dBm、退避 8 s、输入约 1353 token/输出约 473 token（示例单价折算 USD 0.000973）（D07-new-010）

## 适用场景与风险边界：RTOS 网络崩溃项目联网状态机收敛与超…（D07-new-010）

对「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」而言（D07-new-010），最省时间的顺序是先核对任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，再按联网状态机收敛与超时审查执行并保留 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 的原始输出。（记录 S8033-6136/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S8033-6136/2）

把以下内容写入 D07-new-010 的复现记录：画出状态迁移表并对照代码逐条核对（S8033-6136）。在 D07-new-010 的证据表中补一行：检查所有定时器在状态退出时是否取消（编号 S8033-6136）。检查 D07-new-010 时不要漏掉：非法/迟到事件（如旧连接的断开事件）必须被忽略或按连接代次丢弃。（D07-new-010）；把它对应到编号 S8033-6136 的命令输出。

从风险控制角度，状态迁移集中在一处并有日志与断言，禁止多个回调直接改状态变量。（D07-new-010）；在 D07-new-010 中把它写成失败注入或回归用例（S8033-6136）。针对联网状态机收敛与超时审查的落地：Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D07-new-010）；把 D07-new-010 的判定结果写入 S8033-6136。示例值核对行（D07-new-010 / S8033-6136）：121 B、CRC16=0x8B11、-43 dBm、退避 8 s、token 1353/473、费用 USD 0.000973。

如果 ESP-IDF Fatal Errors 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」）。（记录 S8033-6136/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类联网任务 HardFault/竞态/栈溢出故障先读本页清单避免重复踩坑。（记录 S8033-6136/4）

在 D07-new-010 的证据表中补一行：CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D07-new-010）（编号 S8033-6136）。结合联网任务 HardFault/竞态/栈溢出的现场条件，审查联网状态机的所有转移、超时与重入，确保不出现悬挂/乒乓状态：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D07-new-010）；在 D07-new-010 中以 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 复验并登记 S8033-6136。具体到 D07-new-010：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程。本页 S8033-6136 复算样例：0x8B11（CRC16）、121 B 载荷、-43 dBm、8 s、1353/473 token、USD 0.000973，记录于 D07-new-010。

D07-new-010 记录的对象为联网任务 HardFault/竞态/栈溢出，主验证命令 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'`；本文用联网状态机收敛与超时审查组织事实、操作与反例，种子 8033 示例：帧长 121 B、CRC16=0x8B11、RSSI -43 dBm、退避 8 s、输入约 1353 token/输出约 473 token（示例单价折算 USD 0.000973）。（记录 S8033-6136/5） 对 D07-new-010 的预算口径（S8033-6136）：输入 1353 token、输出 473 token、折算 USD 0.000973；伴随 0x8B11/121 B/-43 dBm/8 s 的复算参数。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」）。（记录 S8033-6136/6）

把以下内容写入 D07-new-010 的复现记录：panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs（S8033-6136）。面向联网任务 HardFault/竞态/栈溢出，典型故障现象：HardFault 随机出现（网络负载高时）；若偏差超阈值，按 D07-new-010 的步骤回退（S8033-6136）。工作底稿里应保留这一条：典型故障现象：栈溢出覆盖相邻任务（D07-new-010 / S8033-6136）。

## 操作要点（8 条）（D07-new-010）

1. **范围与完成定义。** 「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」的第一约束是边界：对象联网任务 HardFault/竞态/栈溢出，方法联网状态机收敛与超时审查，禁止把示例值当实测，任何范围外优化另立任务。记录 D07-new-010：对象联网任务 HardFault/竞态/栈溢出，方法联网状态机收敛与超时审查，验收命令 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Fatal Errors 文档，噪声日志先裁剪并保留行号。本页输入标识 review-state-machine，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 8033 示例：帧长 121 B、CRC16=0x8B11、RSSI -43 dBm、退避 8 s、输入约 1353 token/输出约 473 token（示例单价折算 USD 0.000973）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Fatal Errors 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D07-new-010：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D07-new-010：先执行 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D07-new-010）：状态迁移表 100% 覆盖；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D07-new-010）：旧连接断开事件把新连接状态打回 DISCONNECTED；次级风险状态变量被多任务非原子写。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D07-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D07-new-010）：下次重跑 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D07-new-010）

以下命令按联网任务 HardFault/竞态/栈溢出与联网状态机收敛与超时审查的路径改写后执行，输出与版本需保存到证据目录（记录 D07-new-010）。

```bash
idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'
grep -n 'switch.*state\|enum.*state' src/*.c
tcpdump -i any -nn 'tcp port 1883' -w state.pcap
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 8033 示例：帧长 121 B、CRC16=0x8B11、RSSI -43 dBm、退避 8 s、输入约 1353 token/输出约 473 token（示例单价折算 USD 0.000973）
sha256sum evidence_D07-new-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-new-010）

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

## 判定矩阵与证据（D07-new-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」核对：状态迁移表 100% 覆盖 | 是否满足「状态迁移表 100% 覆盖」 | 命令 `idf.py -p /dev/ttyUSB0 monitor \| grep -E… | 通过 / 需复核（D07-new-010） |
| 检查维度 5 | 「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」核对：乱序/重复事件测试通过 | 是否满足「乱序/重复事件测试通过」 | 命令 `idf.py -p /dev/ttyUSB0 monitor \| grep -E… | 通过 / 需复核（D07-new-010） |

## 预算与权限边界表（D07-new-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1353 token / 输出约 473 token | 按示例单价折算 USD 0.000973；种子 8033 示例：帧长 121 B、CRC16=0x8B11、RSSI -43 dBm、退避 8 s、输入约 1353 token/输出约 473 token（示例单价折算 USD 0.000973） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -43 dBm，帧长 121 B，CRC16=0x8B11 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-new-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D07-new-010）

- **误区 1：** 把「旧连接断开事件把新连接状态打回 DISCONNECTED」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-new-010）。纠正：状态变量被多任务非原子写（记录 D07-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D07-new-010）。纠正：无超时导致永远 CONNECTING（记录 D07-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖状态变量被多任务非原子写，必须保留失败输出与 diff（D07-new-010）。纠正：休眠唤醒后状态机残留旧定时器（记录 D07-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8033 示例：帧长 121 B、CRC16=0x8B11、RSSI -43 dBm、退避 8 s、输入约 1353 token/输出约 473 token（示例单价折算 USD 0.000973） 仅作口径说明，上板需仪器与环境记录（D07-new-010）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D07-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-new-010）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D07-new-010）。

## 签字前检查（D07-new-010）

- [ ] 状态迁移表 100% 覆盖（D07-new-010）
- [ ] 乱序/重复事件测试通过（D07-new-010）
- [ ] 每状态均有超时与日志（D07-new-010）
- [ ] 休眠/唤醒状态确定（D07-new-010）
- [ ] 24 h 压力测试 0 HardFault（D07-new-010）
- [ ] 所有任务水线 ≥25%（D07-new-010）
- [ ] 已保存 `idf.py -p /dev/ttyUSB0 monitor | grep -E 'state|STATE'` 的原始输出、退出码与版本/日期（2026-12-16）（D07-new-010）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D07-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-new-010）

## 关联阅读（D07-new-010）

- 配套深化页：[r05-deepen-010-review-state-machine-team-seat.md](r05-deepen-010-review-state-machine-team-seat.md)
- 同模块关联：[r05-002-review-tls-config.md](r05-002-review-tls-config.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与访问日期（D07-new-010）

以下来源用于「RTOS 网络崩溃项目联网状态机收敛与超时审查指南」 口径核对（记录 D07-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-010）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-010）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-010）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-010）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-010）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-010）

---

**上一篇**：[专题：中断/DMA/共享缓冲竞态审查（以太网 PHY）](./r05-009-review-isr-dma-race.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[错误码/重试/降级审查：BLE GATT 实战](./r05-011-review-error-handling.md)
