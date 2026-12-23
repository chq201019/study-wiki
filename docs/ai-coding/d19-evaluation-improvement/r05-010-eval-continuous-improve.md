---
title: "RTOS 网络崩溃项目持续改进闭环指南"
description: "把评测发现的失败模式转为改进项并跟踪闭环；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "rtos-net-crash", "topic/rtos"]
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

# RTOS 网络崩溃项目持续改进闭环指南

「RTOS 网络崩溃项目持续改进闭环指南」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-new-010）。本页按持续改进闭环组织：验收命令为 `python3 tools/failure_cluster.py runs/latest/ --out clusters.j…`，通过标准为「失败聚类有数据」，核验日期 2026-12-16；算例口径种子 195 示例：帧长 83 B、CRC16=0xB1D3、RSSI -70 dBm、退避 1 s、输入约 515 token/输出约 315 token（示例单价折算 USD 0.000532）。

## 事实速查与参数表：RTOS 网络崩溃项目持续改进闭环指南（D19-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D19-new-010 |
| 主题焦点 | 把评测发现的失败模式转为改进项并跟踪闭环；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F,… · 记录 D19-new-010 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D19-new-010 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D19-new-010 |
| 主验证命令 | `python3 tools/failure_cluster.py runs/latest/ --out clusters.j…` · 记录 D19-new-010 |
| 验收指标 | 失败聚类有数据 · 记录 D19-new-010 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D19-new-010 |

## 协议参数与错误码速查：RTOS 网络崩溃项目持续改进闭环指南（D19-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D19-new-010） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 195 示例：帧长 83 B、CRC16=0xB1D3、RSSI -70 dBm、退避 1 s、输入约 515 token/输出约 315 token（示例单价折算 USD 0.000532） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-new-010 的版本、链接与复查周期 |

## 可核验事实清单（D19-new-010）

- **事实 1：** 失败聚类：按错误类型（幻觉/证据缺失/工具误用/越权/格式）统计并排序。（D19-new-010）
- **事实 2：** 每类失败选最高频 1–2 个做专项改进（提示/工具/知识库/模型）。（D19-new-010）
- **事实 3：** 改进后用同一评测集复测确认提升且无副作用。（D19-new-010）
- **事实 4：** 双周复盘记录改进项、负责人、结果与下一轮重点。（D19-new-010）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D19-new-010）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D19-new-010）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D19-new-010）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D19-new-010）
- **事实 9：** 把评测发现的失败模式转为改进项并跟踪闭环：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D19-new-010）
- **事实 10：** 种子 195 示例：帧长 83 B、CRC16=0xB1D3、RSSI -70 dBm、退避 1 s、输入约 515 token/输出约 315 token（示例单价折算 USD 0.000532）（D19-new-010）

## 问题背景与适用边界：RTOS 网络崩溃项目持续改进闭环指南（D19-new-010）

本页 D19-new-010 的讨论边界限定在联网任务 HardFault/竞态/栈溢出：不做无关 refactor，只围绕持续改进闭环收集可验证证据，种子 195 示例：帧长 83 B、CRC16=0xB1D3、RSSI -70 dBm、退避 1 s、输入约 515 token/输出约 315 token（示例单价折算 USD 0.000532）。（记录 S0195-5579/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF Fatal Errors 文档的版本与访问日期。（记录 S0195-5579/2）

现场核对项（D19-new-010）：典型故障现象：任务卡死但看门狗未触发，同时保留 S0195-5579 的原始输出。把以下内容写入 D19-new-010 的复现记录：日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.（S0195-5579）。将日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260 列为 D19-new-010 的必填证据（编号 S0195-5579）。

在执行记录中补充：失败聚类：按错误类型（幻觉/证据缺失/工具误用/越权/格式）统计并排序。（D19-new-010），并由 D19-new-010 的验收清单核对（S0195-5579）。在联网任务 HardFault/竞态/栈溢出任务里，改进后用同一评测集复测确认提升且无副作用。（D19-new-010），随后用 D19-new-010/S0195-5579 的记录对照预期。编号 S0195-5579（D19-new-010）的算例条件：CRC16=0xB1D3，帧长 83 B，信号 -70 dBm，重试退避 1 s，预算 515+315 token（USD 0.000532）。

事实依据来自 ESP-IDF Fatal Errors 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…（补充：见「RTOS 网络崩溃项目持续改进闭环指南」）。（记录 S0195-5579/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S0195-5579/4）

记录 D19-new-010 的关键前提：Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D19-new-010）；对应 S0195-5579 的证据文件。面向联网任务 HardFault/竞态/栈溢出的交叉验证：CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D19-new-010），与 S0195-5579 对应的日志/抓包时间窗一并归档（D19-new-010）。复核 D19-new-010 时逐字确认：把评测发现的失败模式转为改进项并跟踪闭环：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D19-new-010）（S0195-5579）。示例值核对行（D19-new-010 / S0195-5579）：83 B、CRC16=0xB1D3、-70 dBm、退避 1 s、token 515/315、费用 USD 0.000532。

对「RTOS 网络崩溃项目持续改进闭环指南」而言（D19-new-010），最省时间的顺序是先核对任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，再按持续改进闭环执行并保留 `python3 tools/failure_cluster.py runs/latest/ --out clusters.j…` 的原始输出。（记录 S0195-5579/5） 编号 S0195-5579（D19-new-010）的算例条件：CRC16=0xB1D3，帧长 83 B，信号 -70 dBm，重试退避 1 s，预算 515+315 token（USD 0.000532）。本页 D19-new-010 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S0195-5579/6）

复核清单第 D19-new-010 项：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程（编号 S0195-5579）。在联网任务 HardFault/竞态/栈溢出任务里，panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs，随后用 D19-new-010/S0195-5579 的记录对照预期。具体到 D19-new-010：典型故障现象：HardFault 随机出现（网络负载高时）。

## 方法要点（8 条）（D19-new-010）

1. **范围与完成定义。** 「RTOS 网络崩溃项目持续改进闭环指南」的第一约束是边界：对象联网任务 HardFault/竞态/栈溢出，方法持续改进闭环，禁止把示例值当实测，任何范围外优化另立任务。记录 D19-new-010：对象联网任务 HardFault/竞态/栈溢出，方法持续改进闭环，验收命令 `python3 tools/failure_cluster.py runs/latest/ --out clusters.j…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 eval-continuous-improve，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 195 示例：帧长 83 B、CRC16=0xB1D3、RSSI -70 dBm、退避 1 s、输入约 515 token/输出约 315 token（示例单价折算 USD 0.000532）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Fatal Errors 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D19-new-010：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/failure_cluster.py runs/latest/ --out clusters.j…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D19-new-010：先执行 `python3 tools/failure_cluster.py runs/latest/ --out clusters.j…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D19-new-010）：失败聚类有数据；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D19-new-010）：失败不聚类无重点；次级风险改进无复测。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D19-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/failure_cluster.py runs/latest/ --out clusters.j…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D19-new-010）：下次重跑 `python3 tools/failure_cluster.py runs/latest/ --out clusters.j…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D19-new-010）

以下命令按联网任务 HardFault/竞态/栈溢出与持续改进闭环的路径改写后执行，输出与版本需保存到证据目录（记录 D19-new-010）。

```bash
python3 tools/failure_cluster.py runs/latest/ --out clusters.json
python3 tools/eval_compare.py baseline.json current.json
python3 tools/action_track.py list --open
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 195 示例：帧长 83 B、CRC16=0xB1D3、RSSI -70 dBm、退避 1 s、输入约 515 token/输出约 315 token（示例单价折算 USD 0.000532）
sha256sum evidence_D19-new-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-new-010）

```json
{
  "topic": "eval-continuous-improve",
  "domain": "rtos-net-crash",
  "steps": [
    "生成失败聚类报告。",
    "选定改进项并实施。"
  ],
  "checks": [
    "失败聚类有数据",
    "改进项有主有期",
    "复测指标提升"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D19-new-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「RTOS 网络崩溃项目持续改进闭环指南」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「RTOS 网络崩溃项目持续改进闭环指南」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「RTOS 网络崩溃项目持续改进闭环指南」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「RTOS 网络崩溃项目持续改进闭环指南」核对：失败聚类有数据 | 是否满足「失败聚类有数据」 | 命令 `python3 tools/failure_cluster.py runs/latest… | 通过 / 需复核（D19-new-010） |
| 检查维度 5 | 「RTOS 网络崩溃项目持续改进闭环指南」核对：改进项有主有期 | 是否满足「改进项有主有期」 | 命令 `python3 tools/failure_cluster.py runs/latest… | 通过 / 需复核（D19-new-010） |

## 资源与成本口径（D19-new-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 515 token / 输出约 315 token | 按示例单价折算 USD 0.000532；种子 195 示例：帧长 83 B、CRC16=0xB1D3、RSSI -70 dBm、退避 1 s、输入约 515 token/输出约 315 token（示例单价折算 USD 0.000532） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -70 dBm，帧长 83 B，CRC16=0xB1D3 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-new-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D19-new-010）

- **误区 1：** 把「失败不聚类无重点」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-new-010）。纠正：改进无复测（记录 D19-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D19-new-010）。纠正：只改提示不改工具/数据（记录 D19-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖改进无复测，必须保留失败输出与 diff（D19-new-010）。纠正：复盘流于形式（记录 D19-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 195 示例：帧长 83 B、CRC16=0xB1D3、RSSI -70 dBm、退避 1 s、输入约 515 token/输出约 315 token（示例单价折算 USD 0.000532） 仅作口径说明，上板需仪器与环境记录（D19-new-010）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D19-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-new-010）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D19-new-010）。

## 核对清单（D19-new-010）

- [ ] 失败聚类有数据（D19-new-010）
- [ ] 改进项有主有期（D19-new-010）
- [ ] 复测指标提升（D19-new-010）
- [ ] 复盘归档（D19-new-010）
- [ ] 24 h 压力测试 0 HardFault（D19-new-010）
- [ ] 所有任务水线 ≥25%（D19-new-010）
- [ ] 已保存 `python3 tools/failure_cluster.py runs/latest/ --out clusters.j…` 的原始输出、退出码与版本/日期（2026-12-16…（D19-new-010）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D19-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-new-010）

## 延伸阅读（D19-new-010）

- 配套深化页：[r05-deepen-010-eval-continuous-improve-team-seat.md](r05-deepen-010-eval-continuous-improve-team-seat.md)
- 同模块关联：[r05-007-eval-quality-metrics.md](r05-007-eval-quality-metrics.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与访问日期（D19-new-010）

以下来源用于「RTOS 网络崩溃项目持续改进闭环指南」 口径核对（记录 D19-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-010）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-010）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-010）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-010）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-010）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-010）

---

**上一篇**：[专题：标注规范与一致性（以太网 PHY）](./r05-009-eval-labeling.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[A/B 实验与灰度：BLE GATT 实战](./r05-011-eval-ab-experiment.md)
