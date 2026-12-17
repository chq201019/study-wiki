---
title: "深化：R05 专题：重排与上下文压缩（RTOS 网络崩溃）——版本升级回归"
description: "版本升级回归：围绕「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」补充 联网任务 HardFault/竞态/栈溢出 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r05", "知识库与 RAG", "深化", "r05-独立深化", "rtos-net-crash", "topic/rtos"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d10-knowledge-rag/r05-009-rag-rerank.md"
sources:
  - "ESP-IDF Fatal Errors 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Core Dump 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF FreeRTOS 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 看门狗文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R05 专题：重排与上下文压缩（RTOS 网络崩溃）——版本升级回归

「深化：R05 专题：重排与上下文压缩（RTOS 网络崩溃）——版本升级回归」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-deepen-009）。 本页按 版本升级回归 组织：验收命令为 `python3 tools/rerank_eval.py --model bge-reranker --topk 5`，通过标准为「MRR 提升且有对比」，核验日期 2026-12-16；算例口径 种子 1003 示例：帧长 51 B、CRC16=0xC87B、RSSI -53 dBm、退避 8 s、输入约 1323 token/输出约 163 token（示例单价折算 USD 0.000593）。

## 事实速查与参数表：深化：R05 专题：重排与上下文压缩…（D10-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D10-deepen-009 |
| 主题焦点 | 版本升级回归：围绕「R05 专题：重排与上下文压缩（RTOS 网络崩溃）」补充 联网任务 HardFault/竞态/栈溢出 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D10-deepen-009 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D10-deepen-009 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D10-deepen-009 |
| 主验证命令 | `python3 tools/rerank_eval.py --model bge-reranker --topk 5` · 记录 D10-deepen-009 |
| 验收指标 | MRR 提升且有对比 · 记录 D10-deepen-009 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D10-deepen-009 |

## 寄存器与命令速查：深化：R05 专题：重排与上下文压缩…（D10-deepen-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D10-deepen-009） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1003 示例：帧长 51 B、CRC16=0xC87B、RSSI -53 dBm、退避 8 s、输入约 1323 token/输出约 163 token（示例单价折算 USD 0.000593） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-deepen-009 的版本、链接与复查周期 |

## 本页事实清单（D10-deepen-009）

- **事实 1：** 召回 top 20–50 后重排取 top 3–5，减少无关片段干扰。（D10-deepen-009）
- **事实 2：** 重排模型需按领域评估集验证 MRR 提升，并核算延迟/成本。（D10-deepen-009）
- **事实 3：** 片段压缩保留事实句与出处，去除导航/页眉/广告等噪声。（D10-deepen-009）
- **事实 4：** 对表格/位域块不做摘要改写，保留原结构。（D10-deepen-009）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D10-deepen-009）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D10-deepen-009）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D10-deepen-009）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）。（D10-deepen-009）
- **事实 9：** 对召回候选做重排与片段压缩，提高 top-k 精度并控制 token：本页采用 联网任务 HardFault/竞态/栈溢出 作为落地对象，示例值均标注条件（D10-deepen-009）
- **事实 10：** 种子 1003 示例：帧长 51 B、CRC16=0xC87B、RSSI -53 dBm、退避 8 s、输入约 1323 token/输出约 163 token（示例单价折算 USD 0.000593）（D10-deepen-009）

## 对象拆解与边界：深化：R05 专题：重排与上下文压缩…（D10-deepen-009）

页面 D10-deepen-009 面向需要交付结果的读者：核心是 联网任务 HardFault/竞态/栈溢出 的 版本升级回归，参数按 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 核对，种子 1003 示例：帧长 51 B、CRC16=0xC87B、RSSI -53 dBm、退避 8 s、输入约 1323 token/输出约 163 token（示例单价折算 USD 0.000593）。（记录 S1003-1093/1） 事实依据来自 ESP-IDF Fatal Errors 文档 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…。（记录 S1003-1093/2）

在 D10-deepen-009 的核查（编号 S1003-1093）中，J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计。 把以下内容写入 D10-deepen-009 的复现记录：典型故障现象：任务卡死但看门狗未触发（S1003-1093）。 具体到 D10-deepen-009：日志样例：Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled.。

另一条可核验信息：日志样例：Core 0 register dump: PC : 0x42012345 PS : 0x00060033；它决定 联网任务 HardFault/竞态/栈溢出 的排错顺序与回退点（D10-deepen-009 / S1003-1093）。 另一条可核验信息：接入重排模型并调 top-k；它决定 联网任务 HardFault/竞态/栈溢出 的排错顺序与回退点（D10-deepen-009 / S1003-1093）。 对 D10-deepen-009 的预算口径（S1003-1093）：输入 1323 token、输出 163 token、折算 USD 0.000593；伴随 0xC87B/51 B/-53 dBm/8 s 的复算参数。

团队复用时把本页的检查清单和模板放入 联网任务 HardFault/竞态/栈溢出 的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「深化：R05 专题：重排与上下文压缩（RTOS 网络崩溃）——版本升级回归」）。（记录 S1003-1093/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 联网任务 HardFault/竞态/栈溢出 故障先读本页清单避免重复踩坑。（记录 S1003-1093/4）

复核清单第 D10-deepen-009 项：召回 top 20–50 后重排取 top 3–5，减少无关片段干扰。（D10-deepen-009）（编号 S1003-1093）。 从风险控制角度，片段压缩保留事实句与出处，去除导航/页眉/广告等噪声。（D10-deepen-009）；在 D10-deepen-009 中把它写成失败注入或回归用例（S1003-1093）。 工作底稿里应保留这一条：Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐（补充：见「深化：R05 专题：重排与上下文压缩（RTOS 网络崩溃）——版本升级回归」）。（D10-deepen-009）（D10-deepen-009 / S1003-1093）。 编号 S1003-1093（D10-deepen-009）的算例条件：CRC16=0xC87B，帧长 51 B，信号 -53 dBm，重试退避 8 s，预算 1323+163 token（USD 0.000593）。

「深化：R05 专题：重排与上下文压缩（RTOS 网络崩溃）——版本升级回归」是 D10-deepen-009 的核心记录：对象 联网任务 HardFault/竞态/栈溢出，方法 版本升级回归，所有数值均标注来源/测试条件，种子 1003 示例：帧长 51 B、CRC16=0xC87B、RSSI -53 dBm、退避 8 s、输入约 1323 token/输出约 163 token（示例单价折算 USD 0.000593）。（记录 S1003-1093/5） 对 D10-deepen-009 的预算口径（S1003-1093）：输入 1323 token、输出 163 token、折算 USD 0.000593；伴随 0xC87B/51 B/-53 dBm/8 s 的复算参数。 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：R05 专题：重排与上下文压缩（RTOS 网络崩溃）——版本升级回归」）。（记录 S1003-1093/6）

围绕 D10-deepen-009，CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D10-deepen-009）；该条对应记录编号 S1003-1093。 结合 版本升级回归，对召回候选做重排与片段压缩，提高 top-k 精度并控制 token：本页采用 联网任务 HardFault/竞态/栈溢出 作为落地对象，示例值均标注条件（D10-deepen-009）；若与预期不符，按 S1003-1093 回到原始证据定位（D10-deepen-009）。 在 D10-deepen-009 的证据表中补一行：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程（编号 S1003-1093）。

## 交付要点（8 条）（D10-deepen-009）

1. **范围与完成定义。** 「深化：R05 专题：重排与上下文压缩（RTOS 网络崩溃）——版本升级回归」的第一约束是边界：对象 联网任务 HardFault/竞态/栈溢出，方法 版本升级回归，禁止把示例值当实测，任何范围外优化另立任务。 记录 D10-deepen-009：对象 联网任务 HardFault/竞态/栈溢出，方法 版本升级回归，验收命令 `python3 tools/rerank_eval.py --model bge-reranker --topk 5`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 rag-rerank-upgrade-regression，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算 种子 1003 示例：帧长 51 B、CRC16=0xC87B、RSSI -53 dBm、退避 8 s、输入约 1323 token/输出约 163 token（示例单价折算 USD 0.000593）。
3. **事实参数与口径。** 参数与寄存器以 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 为准，写清单位、位宽与条件（如 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…）；涉及写 1 清除/只读位需回读确认。 核验口径 D10-deepen-009：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D10-deepen-009：先执行 `python3 tools/rerank_eval.py --model bge-reranker --topk 5` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D10-deepen-009）：MRR 提升且有对比；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D10-deepen-009）：重排延迟过高影响交互；次级风险 压缩丢失关键条件/单位。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 1003 示例：帧长 51 B、CRC16=0xC87B、RSSI -53 dBm、退避 8 s、输入约 1323 token/输出约 163 token（示例单价折算 USD 0.000593） 记录。 边界记录（D10-deepen-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D10-deepen-009）：下次重跑 `python3 tools/rerank_eval.py --model bge-reranker --topk 5`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D10-deepen-009）

以下命令按 联网任务 HardFault/竞态/栈溢出 与 版本升级回归 的路径改写后执行，输出与版本需保存到证据目录（记录 D10-deepen-009）（补充：见「深化：R05 专题：重排与上下文压缩（RTOS 网络崩溃）——版本升级回归」）。

```bash
python3 tools/rerank_eval.py --model bge-reranker --topk 5
python3 tools/compress_ctx.py --max-tokens 1500
python3 -m tools.rag_eval --topk 5 --rerank
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 1003 示例：帧长 51 B、CRC16=0xC87B、RSSI -53 dBm、退避 8 s、输入约 1323 token/输出约 163 token（示例单价折算 USD 0.000593）
sha256sum evidence_D10-deepen-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-deepen-009）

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

## 核对、判定与证据矩阵（D10-deepen-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：R05 专题：重排与上下文压缩（RTOS…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「深化：R05 专题：重排与上下文压缩（RTOS…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「深化：R05 专题：重排与上下文压缩（RTOS…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「深化：R05 专题：重排与上下文压缩（RTOS…」核对：MRR 提升且有对比 | 是否满足「MRR 提升且有对比」 | 命令 `python3 tools/rerank_eval.py --model… | 通过 / 需复核（D10-deepen-009） |
| 检查维度 5 | 「深化：R05 专题：重排与上下文压缩（RTOS…」核对：压缩后引用仍准确 | 是否满足「压缩后引用仍准确」 | 命令 `python3 tools/rerank_eval.py --model… | 通过 / 需复核（D10-deepen-009） |

## 成本与时间口径（D10-deepen-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1323 token / 输出约 163 token | 按示例单价折算 USD 0.000593；种子 1003 示例：帧长 51 B、CRC16=0xC87B、RSSI -53 dBm、退避 8 s、输入约 1323 token/输出约 163 token（示例单价折算 USD 0.000593） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -53 dBm，帧长 51 B，CRC16=0xC87B | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-deepen-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D10-deepen-009）

- **误区 1：** 把「重排延迟过高影响交互」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-deepen-009）。 纠正：压缩丢失关键条件/单位（记录 D10-deepen-009）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档 的适用版本/章节需与 联网任务 HardFault/竞态/栈溢出 匹配（D10-deepen-009）。 纠正：表格被破坏（记录 D10-deepen-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 压缩丢失关键条件/单位，必须保留失败输出与 diff（D10-deepen-009）。 纠正：未评估直接上线（记录 D10-deepen-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1003 示例：帧长 51 B、CRC16=0xC87B、RSSI -53 dBm、退避 8 s、输入约 1323 token/输出约 163 token（示例单价折算 USD 0.000593） 仅作口径说明，上板需仪器与环境记录（D10-deepen-009）。 纠正：网络回调中阻塞/递归导致栈溢出（记录 D10-deepen-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-deepen-009）。 纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D10-deepen-009）。

## 验收检查清单（D10-deepen-009）

- [ ] MRR 提升且有对比（D10-deepen-009）
- [ ] 压缩后引用仍准确（D10-deepen-009）
- [ ] 表格块保持完整（D10-deepen-009）
- [ ] 延迟可接受（D10-deepen-009）
- [ ] 24 h 压力测试 0 HardFault（D10-deepen-009）
- [ ] 所有任务水线 ≥25%（D10-deepen-009）
- [ ] 已保存 `python3 tools/rerank_eval.py --model bge-reranker --topk 5` 的原始输出、退出码与版本/日期（2026-12-16）（D10-deepen-009）
- [ ] 已核对 ESP-IDF Fatal Errors 文档 的适用版本/章节并标注来源（D10-deepen-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-deepen-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-deepen-009）

## 关联阅读（D10-deepen-009）

- R05 基础页：[r05-009-rag-rerank.md](r05-009-rag-rerank.md)
- 同模块关联：[r05-deepen-002-rag-register-manual-index-handoff.md](r05-deepen-002-rag-register-manual-index-handoff.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 引用来源与核验（D10-deepen-009）

以下来源用于「深化：R05 专题：重排与上下文压缩（RTOS 网络崩溃…」R05 口径核对（记录 D10-deepen-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-009）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-009）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-009）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-009）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-009）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-009）
