---
title: "深化：评测回归门禁：RTOS 网络崩溃 R05 实战——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「评测回归门禁：RTOS 网络崩溃 R05 实战」补充 联网任务 HardFault/竞态/栈溢出 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r05", "评测与持续改进", "深化", "r05-独立深化", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d19-evaluation-improvement/r05-006-eval-regression.md"
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：评测回归门禁：RTOS 网络崩溃 R05 实战——网络出口、代理与离线回退

「深化：评测回归门禁：RTOS 网络崩溃 R05 实战——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-deepen-006）。 本页按 网络出口、代理与离线回退 组织：验收命令为 `python3 tools/eval_gate.py --baseline baseline.json --current …`，通过标准为「指标/版本/种子记录」，核验日期 2026-12-16；算例口径 种子 9793 示例：帧长 81 B、CRC16=0x2BF1、RSSI -43 dBm、退避 8 s、输入约 1713 token/输出约 313 token（示例单价折算 USD 0.000889）。

## 事实速查与参数表：深化：评测回归门禁：RTOS 网络崩溃…（D19-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D19-deepen-006 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「评测回归门禁：RTOS 网络崩溃 R05 实战」补充 联网任务 HardFault/竞态/栈溢出 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-006 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D19-deepen-006 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D19-deepen-006 |
| 主验证命令 | `python3 tools/eval_gate.py --baseline baseline.json --current …` · 记录 D19-deepen-006 |
| 验收指标 | 指标/版本/种子记录 · 记录 D19-deepen-006 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D19-deepen-006 |

## 寄存器与命令速查：深化：评测回归门禁：RTOS 网络崩溃…（D19-deepen-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D19-deepen-006） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9793 示例：帧长 81 B、CRC16=0x2BF1、RSSI -43 dBm、退避 8 s、输入约 1713 token/输出约 313 token（示例单价折算 USD 0.000889） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-deepen-006 的版本、链接与复查周期 |

## 10 条具体事实（D19-deepen-006）

- **事实 1：** 每次提示/模型/工具/知识库变更跑固定评测集，对比基线指标与阈值。（D19-deepen-006）
- **事实 2：** 退化超过阈值（如成功率 -3%）阻断发布并输出差异样本。（D19-deepen-006）
- **事实 3：** 评测运行记录模型版本、温度、工具版本与随机种子。（D19-deepen-006）
- **事实 4：** 允许人工豁免但需记录原因与到期时间。（D19-deepen-006）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D19-deepen-006）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D19-deepen-006）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D19-deepen-006）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）。（D19-deepen-006）
- **事实 9：** 将评测集与基线指标接入变更门禁，防止提示/模型/工具有更新退化：本页采用 联网任务 HardFault/竞态/栈溢出 作为落地对象，示例值均标注条件（D19-deepen-006）
- **事实 10：** 种子 9793 示例：帧长 81 B、CRC16=0x2BF1、RSSI -43 dBm、退避 8 s、输入约 1713 token/输出约 313 token（示例单价折算 USD 0.000889）（D19-deepen-006）

## 场景拆解与工程边界：深化：评测回归门禁：RTOS 网络崩溃…（D19-deepen-006）

本页 D19-deepen-006 处理「深化：评测回归门禁：RTOS 网络崩溃 R05 实战——网络出口、代理与离线回退」，对象锁定为 联网任务 HardFault/竞态/栈溢出，方法以 网络出口、代理与离线回退 为主线，先固定 种子 9793 示例：帧长 81 B、CRC16=0x2BF1、RSSI -43 dBm、退避 8 s、输入约 1713 token/输出约 313 token（示例单价折算 USD 0.000889）。（记录 S9793-5557/1） 把正常与异常现象都转为可判定条目，并保存到 联网任务 HardFault/竞态/栈溢出 的证据目录；参数 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…。（记录 S9793-5557/2）

工作底稿里应保留这一条：FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）。（D19-deepen-006）（D19-deepen-006 / S9793-5557）。 检查 D19-deepen-006 时不要漏掉：种子 9793 示例：帧长 81 B、CRC16=0x2BF1、RSSI -43 dBm、退避 8 s、输入约 1713 token/输出约 313 token（示例单价折算 USD 0.000889）（D19-deepen-006）；把它对应到编号 S9793-5557 的命令输出。 围绕 D19-deepen-006，Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace；该条对应记录编号 S9793-5557。

面向 联网任务 HardFault/竞态/栈溢出，panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs；若偏差超阈值，按 D19-deepen-006 的步骤回退（S9793-5557）。 在执行记录中补充：典型故障现象：HardFault 随机出现（网络负载高时），并由 D19-deepen-006 的验收清单核对（S9793-5557）。 编号 S9793-5557（D19-deepen-006）的算例条件：CRC16=0x2BF1，帧长 81 B，信号 -43 dBm，重试退避 8 s，预算 1713+313 token（USD 0.000889）（补充：见「深化：评测回归门禁：RTOS 网络崩溃 R05 实战——网络出口、代理与离线回退」）。

执行顺序采用单变量：先记录基线 `python3 tools/eval_gate.py --baseline baseline.json --current …`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「深化：评测回归门禁：RTOS 网络崩溃 R05 实战——网络出口、代理与离线回退」）。（记录 S9793-5557/3） 验收以「指标/版本/种子记录」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S9793-5557/4）

围绕 D19-deepen-006，典型故障现象：栈溢出覆盖相邻任务；该条对应记录编号 S9793-5557。 把上述事实落到 联网任务 HardFault/竞态/栈溢出 场景：日志样例：Core 0 register dump: PC : 0x42012345 PS : 0x00060033，最终以 `python3 tools/eval_gate.py --baseline baseline.json --current …` 输出复核（D19-deepen-006 / S9793-5557）。 对 D19-deepen-006 的验收而言，配置 CI 评测作业与基线；核对通过后登记 S9793-5557。 编号 S9793-5557（D19-deepen-006）的算例条件：CRC16=0x2BF1，帧长 81 B，信号 -43 dBm，重试退避 8 s，预算 1713+313 token（USD 0.000889）（补充：见「深化：评测回归门禁：RTOS 网络崩溃 R05 实战——网络出口、代理与离线回退」）。

页面 D19-deepen-006 以 联网任务 HardFault/竞态/栈溢出 为中心，不做范围外改动；主线 网络出口、代理与离线回退，种子 9793 示例：帧长 81 B、CRC16=0x2BF1、RSSI -43 dBm、退避 8 s、输入约 1713 token/输出约 313 token（示例单价折算 USD 0.000889）。（记录 S9793-5557/5） 示例值核对行（D19-deepen-006 / S9793-5557）：81 B、CRC16=0x2BF1、-43 dBm、退避 8 s、token 1713/313、费用 USD 0.000889。 本页 D19-deepen-006 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S9793-5557/6）

在 D19-deepen-006 的证据表中补一行：退化超过阈值（如成功率 -3%）阻断发布并输出差异样本。（D19-deepen-006）（编号 S9793-5557）。 另一条可核验信息：允许人工豁免但需记录原因与到期时间。（D19-deepen-006）；它决定 联网任务 HardFault/竞态/栈溢出 的排错顺序与回退点（D19-deepen-006 / S9793-5557）（补充：见「深化：评测回归门禁：RTOS 网络崩溃 R05 实战——网络出口、代理与离线回退」）。 在 D19-deepen-006 的核查（编号 S9793-5557）中，Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D19-deepen-006）。

## 关键结论与口径（8 条）（D19-deepen-006）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/eval_gate.py --baseline baseline.json --current …` 的退出码/摘要，再决定是否修改配置或代码。 记录 D19-deepen-006：对象 联网任务 HardFault/竞态/栈溢出，方法 网络出口、代理与离线回退，验收命令 `python3 tools/eval_gate.py --baseline baseline.json --current …`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Fatal Errors 文档，噪声日志先裁剪并保留行号。 本页输入标识 eval-regression-egress-offline，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算 种子 9793 示例：帧长 81 B、CRC16=0x2BF1、RSSI -43 dBm、退避 8 s、输入约 1713 token/输出约 313 token（示例单价折算 USD 0.000889）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 9793 示例：帧长 81 B、CRC16=0x2BF1、RSSI -43 dBm、退避 8 s、输入约 1713 token/输出约 313 token（示例单价折算 USD 0.000889） 仅用于说明计算口径。 核验口径 D19-deepen-006：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D19-deepen-006：先执行 `python3 tools/eval_gate.py --baseline baseline.json --current …` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D19-deepen-006）：指标/版本/种子记录；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D19-deepen-006）：评测不稳定导致误报；次级风险 基线过期不更新。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D19-deepen-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D19-deepen-006）：下次重跑 `python3 tools/eval_gate.py --baseline baseline.json --current …`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D19-deepen-006）

以下命令按 联网任务 HardFault/竞态/栈溢出 与 网络出口、代理与离线回退 的路径改写后执行，输出与版本需保存到证据目录（记录 D19-deepen-006）（补充：见「深化：评测回归门禁：RTOS 网络崩溃 R05 实战——网络出口、代理与离线回退」）。

```bash
python3 tools/eval_gate.py --baseline baseline.json --current current.json --max-drop 0.03
python3 tools/eval_diff.py baseline.json current.json
git rev-parse HEAD > eval_run_meta.txt
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 9793 示例：帧长 81 B、CRC16=0x2BF1、RSSI -43 dBm、退避 8 s、输入约 1713 token/输出约 313 token（示例单价折算 USD 0.000889）
sha256sum evidence_D19-deepen-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-deepen-006）

```json
{
  "topic": "eval-regression",
  "domain": "rtos-net-crash",
  "steps": [
    "确定关键指标与阈值。",
    "配置 CI 评测作业与基线。"
  ],
  "checks": [
    "指标/版本/种子记录",
    "退化可阻断",
    "豁免有期"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D19-deepen-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：评测回归门禁：RTOS 网络崩溃 R05…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「深化：评测回归门禁：RTOS 网络崩溃 R05…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「深化：评测回归门禁：RTOS 网络崩溃 R05…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「深化：评测回归门禁：RTOS 网络崩溃 R05…」核对：指标/版本/种子记录 | 是否满足「指标/版本/种子记录」 | 命令 `python3 tools/eval_gate.py --baseline… | 通过 / 需复核（D19-deepen-006） |
| 检查维度 5 | 「深化：评测回归门禁：RTOS 网络崩溃 R05…」核对：退化可阻断 | 是否满足「退化可阻断」 | 命令 `python3 tools/eval_gate.py --baseline… | 通过 / 需复核（D19-deepen-006） |

## 预算与权限边界表（D19-deepen-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1713 token / 输出约 313 token | 按示例单价折算 USD 0.000889；种子 9793 示例：帧长 81 B、CRC16=0x2BF1、RSSI -43 dBm、退避 8 s、输入约 1713 token/输出约 313 token（示例单价折算 USD 0.000889） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -43 dBm，帧长 81 B，CRC16=0x2BF1 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-deepen-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D19-deepen-006）

- **误区 1：** 把「评测不稳定导致误报」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-deepen-006）。 纠正：基线过期不更新（记录 D19-deepen-006）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档 的适用版本/章节需与 联网任务 HardFault/竞态/栈溢出 匹配（D19-deepen-006）。 纠正：豁免滥用（记录 D19-deepen-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 基线过期不更新，必须保留失败输出与 diff（D19-deepen-006）。 纠正：只跑子集掩盖退化（记录 D19-deepen-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9793 示例：帧长 81 B、CRC16=0x2BF1、RSSI -43 dBm、退避 8 s、输入约 1713 token/输出约 313 token（示例单价折算 USD 0.000889） 仅作口径说明，上板需仪器与环境记录（D19-deepen-006）。 纠正：网络回调中阻塞/递归导致栈溢出（记录 D19-deepen-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-deepen-006）。 纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D19-deepen-006）。

## 验收核对表（D19-deepen-006）

- [ ] 指标/版本/种子记录（D19-deepen-006）
- [ ] 退化可阻断（D19-deepen-006）
- [ ] 豁免有期（D19-deepen-006）
- [ ] 评测集定期更新（D19-deepen-006）
- [ ] 24 h 压力测试 0 HardFault（D19-deepen-006）
- [ ] 所有任务水线 ≥25%（D19-deepen-006）
- [ ] 已保存 `python3 tools/eval_gate.py --baseline baseline.json --current …` 的原始输出、退出码与版本/日期（2026-12-16…（D19-deepen-006）
- [ ] 已核对 ESP-IDF Fatal Errors 文档 的适用版本/章节并标注来源（D19-deepen-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-deepen-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-deepen-006）

## 延伸阅读（D19-deepen-006）

- R05 基础页：[r05-006-eval-regression.md](r05-006-eval-regression.md)
- 同模块关联：[r05-deepen-010-eval-continuous-improve-team-seat.md](r05-deepen-010-eval-continuous-improve-team-seat.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与口径核对（D19-deepen-006）

以下来源用于「深化：评测回归门禁：RTOS 网络崩溃 R05 实战——网络出口…」R05 口径核对（记录 D19-deepen-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-006）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-006）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-006）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-006）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-006）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-006）
