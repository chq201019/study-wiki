---
title: "R05 专题：重排与上下文压缩（RTOS 网络崩溃）"
description: "对召回候选做重排与片段压缩，提高 top-k 精度并控制 token；结合 联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) /…（第2层 R05，核验日期 2026-12-16）。"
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

# R05 专题：重排与上下文压缩（RTOS 网络崩溃）

「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-new-009）。 本页按 重排与上下文压缩 组织：验收命令为 `python3 tools/rerank_eval.py --model bge-reranker --topk 5`，通过标准为「MRR 提升且有对比」，核验日期 2026-12-16；算例口径 种子 990 示例：帧长 38 B、CRC16=0x9A7E、RSSI -40 dBm、退避 1 s、输入约 1310 token/输出约 150 token（示例单价折算 USD 0.000573）。

## 场景事实卡：R05 专题：重排与上下文压缩（RTOS…（D10-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D10-new-009 |
| 主题焦点 | 对召回候选做重排与片段压缩，提高 top-k 精度并控制 token；结合 联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4… · 记录 D10-new-009 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D10-new-009 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D10-new-009 |
| 主验证命令 | `python3 tools/rerank_eval.py --model bge-reranker --topk 5` · 记录 D10-new-009 |
| 验收指标 | MRR 提升且有对比 · 记录 D10-new-009 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D10-new-009 |

## 关键字段与命令速查表：R05 专题：重排与上下文压缩（RTOS…（D10-new-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D10-new-009） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 990 示例：帧长 38 B、CRC16=0x9A7E、RSSI -40 dBm、退避 1 s、输入约 1310 token/输出约 150 token（示例单价折算 USD 0.000573） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-new-009 的版本、链接与复查周期 |

## 事实与参数记录（D10-new-009）

- **事实 1：** 召回 top 20–50 后重排取 top 3–5，减少无关片段干扰。（D10-new-009）
- **事实 2：** 重排模型需按领域评估集验证 MRR 提升，并核算延迟/成本。（D10-new-009）
- **事实 3：** 片段压缩保留事实句与出处，去除导航/页眉/广告等噪声。（D10-new-009）
- **事实 4：** 对表格/位域块不做摘要改写，保留原结构。（D10-new-009）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D10-new-009）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D10-new-009）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D10-new-009）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）。（D10-new-009）
- **事实 9：** 对召回候选做重排与片段压缩，提高 top-k 精度并控制 token：本页采用 联网任务 HardFault/竞态/栈溢出 作为落地对象，示例值均标注条件（D10-new-009）
- **事实 10：** 种子 990 示例：帧长 38 B、CRC16=0x9A7E、RSSI -40 dBm、退避 1 s、输入约 1310 token/输出约 150 token（示例单价折算 USD 0.000573）（D10-new-009）

## 场景说明与限制条件：R05 专题：重排与上下文压缩（RTOS…（D10-new-009）

把「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」当作一次可复跑的小工程（D10-new-009）：对象 联网任务 HardFault/竞态/栈溢出，关键约束 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…，并用 重排与上下文压缩 固定变量。（记录 S0990-8151/1） 事实依据来自 ESP-IDF Fatal Errors 文档 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…。（记录 S0990-8151/2）

对 D10-new-009 而言，召回 top 20–50 后重排取 top 3–5，减少无关片段干扰。（D10-new-009），这是后续判定与回归的依据（S0990-8151）。 检查 D10-new-009 时不要漏掉：片段压缩保留事实句与出处，去除导航/页眉/广告等噪声。（D10-new-009）；把它对应到编号 S0990-8151 的命令输出。 记录 D10-new-009 的关键前提：Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D10-new-009）；对应 S0990-8151 的证据文件。

结合 联网任务 HardFault/竞态/栈溢出 的现场条件，Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D10-new-009）；在 D10-new-009 中以 `python3 tools/rerank_eval.py --model bge-reranker --topk 5` 复验并登记 S0990-8151。 面向 联网任务 HardFault/竞态/栈溢出 的交叉验证：FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）。（D10-new-009），与 S0990-8151 对应的日志/抓包时间窗一并归档（D10-new-009）。 对 D10-new-009 的预算口径（S0990-8151）：输入 1310 token、输出 150 token、折算 USD 0.000573；伴随 0x9A7E/38 B/-40 dBm/1 s 的复算参数。

如果 ESP-IDF Fatal Errors 文档 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」）。（记录 S0990-8151/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S0990-8151/4）

复核 D10-new-009 时逐字确认：种子 990 示例：帧长 38 B、CRC16=0x9A7E、RSSI -40 dBm、退避 1 s、输入约 1310 token/输出约 150 token（示例单价折算 USD 0.000573）（D10-new-009）（S0990-8151）。 面向 联网任务 HardFault/竞态/栈溢出 的交叉验证：Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace，与 S0990-8151 对应的日志/抓包时间窗一并归档（D10-new-009）。 将 J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 列为 D10-new-009 的必填证据（编号 S0990-8151）。 本页 S0990-8151 复算样例：0x9A7E（CRC16）、38 B 载荷、-40 dBm、1 s、1310/150 token、USD 0.000573，记录于 D10-new-009。

本页 D10-new-009 处理「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」，对象锁定为 联网任务 HardFault/竞态/栈溢出，方法以 重排与上下文压缩 为主线，先固定 种子 990 示例：帧长 38 B、CRC16=0x9A7E、RSSI -40 dBm、退避 1 s、输入约 1310 token/输出约 150 token（示例单价折算 USD 0.000573）。（记录 S0990-8151/5） 示例值核对行（D10-new-009 / S0990-8151）：38 B、CRC16=0x9A7E、-40 dBm、退避 1 s、token 1310/150、费用 USD 0.000573。 遗留项须写清影响范围、临时绕过方式与到期复查日；D10-new-009 记录不得只留结论。（记录 S0990-8151/6）

记录 D10-new-009 的关键前提：典型故障现象：任务卡死但看门狗未触发；对应 S0990-8151 的证据文件。 在 联网任务 HardFault/竞态/栈溢出 任务里，日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.，随后用 D10-new-009/S0990-8151 的记录对照预期。 现场核对项（D10-new-009）：日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260，同时保留 S0990-8151 的原始输出。

## 实践要点速览（8 条）（D10-new-009）

1. **范围与完成定义。** 处理「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」时先固定完成定义：以 `python3 tools/rerank_eval.py --model bge-reranker --topk 5` 复跑并满足「MRR 提升且有对比」，改动范围限定在 联网任务 HardFault/竞态/栈溢出，不顺手修改无关模块。 记录 D10-new-009：对象 联网任务 HardFault/竞态/栈溢出，方法 重排与上下文压缩，验收命令 `python3 tools/rerank_eval.py --model bge-reranker --topk 5`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 rag-rerank，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算 种子 990 示例：帧长 38 B、CRC16=0x9A7E、RSSI -40 dBm、退避 1 s、输入约 1310 token/输出约 150 token（示例单价折算 USD 0.000573）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 990 示例：帧长 38 B、CRC16=0x9A7E、RSSI -40 dBm、退避 1 s、输入约 1310 token/输出约 150 token（示例单价折算 USD 0.000573） 仅用于说明计算口径。 核验口径 D10-new-009：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D10-new-009：先执行 `python3 tools/rerank_eval.py --model bge-reranker --topk 5` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D10-new-009）：MRR 提升且有对比；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：重排延迟过高影响交互；次级风险：压缩丢失关键条件/单位。两者都应写成反例/失败注入并加入回归集。 反例记录（D10-new-009）：重排延迟过高影响交互；次级风险 压缩丢失关键条件/单位。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D10-new-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/rerank_eval.py --model bge-reranker --topk 5` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D10-new-009）：下次重跑 `python3 tools/rerank_eval.py --model bge-reranker --topk 5`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D10-new-009）

以下命令按 联网任务 HardFault/竞态/栈溢出 与 重排与上下文压缩 的路径改写后执行，输出与版本需保存到证据目录（记录 D10-new-009）。

```bash
python3 tools/rerank_eval.py --model bge-reranker --topk 5
python3 tools/compress_ctx.py --max-tokens 1500
python3 -m tools.rag_eval --topk 5 --rerank
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 990 示例：帧长 38 B、CRC16=0x9A7E、RSSI -40 dBm、退避 1 s、输入约 1310 token/输出约 150 token（示例单价折算 USD 0.000573）
sha256sum evidence_D10-new-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-new-009）

```json
{
  "topic": "rag-rerank",
  "domain": "rtos-net-crash",
  "steps": [
    "构建候选集与标注相关性。",
    "接入重排模型并调 top-k。"
  ],
  "checks": [
    "MRR 提升且有对比",
    "压缩后引用仍准确",
    "表格块保持完整"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D10-new-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」核对：MRR 提升且有对比 | 是否满足「MRR 提升且有对比」 | 命令 `python3 tools/rerank_eval.py --model… | 通过 / 需复核（D10-new-009） |
| 检查维度 5 | 「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」核对：压缩后引用仍准确 | 是否满足「压缩后引用仍准确」 | 命令 `python3 tools/rerank_eval.py --model… | 通过 / 需复核（D10-new-009） |

## token/重试预算表（D10-new-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1310 token / 输出约 150 token | 按示例单价折算 USD 0.000573；种子 990 示例：帧长 38 B、CRC16=0x9A7E、RSSI -40 dBm、退避 1 s、输入约 1310 token/输出约 150 token（示例单价折算 USD 0.000573） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -40 dBm，帧长 38 B，CRC16=0x9A7E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-new-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D10-new-009）

- **误区 1：** 把「重排延迟过高影响交互」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-new-009）。 纠正：压缩丢失关键条件/单位（记录 D10-new-009）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档 的适用版本/章节需与 联网任务 HardFault/竞态/栈溢出 匹配（D10-new-009）。 纠正：表格被破坏（记录 D10-new-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 压缩丢失关键条件/单位，必须保留失败输出与 diff（D10-new-009）。 纠正：未评估直接上线（记录 D10-new-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 990 示例：帧长 38 B、CRC16=0x9A7E、RSSI -40 dBm、退避 1 s、输入约 1310 token/输出约 150 token（示例单价折算 USD 0.000573） 仅作口径说明，上板需仪器与环境记录（D10-new-009）。 纠正：网络回调中阻塞/递归导致栈溢出（记录 D10-new-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-new-009）。 纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D10-new-009）。

## 核对清单（D10-new-009）

- [ ] MRR 提升且有对比（D10-new-009）
- [ ] 压缩后引用仍准确（D10-new-009）
- [ ] 表格块保持完整（D10-new-009）
- [ ] 延迟可接受（D10-new-009）
- [ ] 24 h 压力测试 0 HardFault（D10-new-009）
- [ ] 所有任务水线 ≥25%（D10-new-009）
- [ ] 已保存 `python3 tools/rerank_eval.py --model bge-reranker --topk 5` 的原始输出、退出码与版本/日期（2026-12-16）（D10-new-009）
- [ ] 已核对 ESP-IDF Fatal Errors 文档 的适用版本/章节并标注来源（D10-new-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-new-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-new-009）

## 延伸阅读（D10-new-009）

- R05 配套深化页：[r05-deepen-009-rag-rerank-upgrade-regression.md](r05-deepen-009-rag-rerank-upgrade-regression.md)
- 同模块关联：[r05-002-rag-register-manual-index.md](r05-002-rag-register-manual-index.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 引用来源与核验（D10-new-009）

以下来源用于「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」R05 口径核对（记录 D10-new-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）
