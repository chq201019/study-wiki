---
title: "波形/原理图多模态检索——面向RTOS 网络崩溃的操作与验收"
description: "索引示波器截图、逻辑分析仪与原理图 PDF，支持图像+文本联合检索；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "rtos-net-crash", "topic/rtos"]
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

# 波形/原理图多模态检索——面向RTOS 网络崩溃的操作与验收

「波形/原理图多模态检索——面向RTOS 网络崩溃的操作与验收」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-new-013）。本页按波形/原理图多模态检索组织：验收命令为 `python3 tools/vision_index.py waveforms/ --meta meta.json`，通过标准为「描述与图像人工抽检一致」，核验日期 2026-12-16；算例口径种子 1378 示例：帧长 66 B、CRC16=0x0AC2、RSSI -43 dBm、退避 8 s、输入约 1698 token/输出约 538 token（示例单价折算 USD 0.001155）。

## 工程锚点表：波形/原理图多模态检索——面向RTOS…（D10-new-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D10-new-013 |
| 主题焦点 | 索引示波器截图、逻辑分析仪与原理图 PDF，支持图像+文本联合检索；结合联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4… · 记录 D10-new-013 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D10-new-013 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D10-new-013 |
| 主验证命令 | `python3 tools/vision_index.py waveforms/ --meta meta.json` · 记录 D10-new-013 |
| 验收指标 | 描述与图像人工抽检一致 · 记录 D10-new-013 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D10-new-013 |

## 寄存器与命令速查：波形/原理图多模态检索——面向RTOS…（D10-new-013）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D10-new-013） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1378 示例：帧长 66 B、CRC16=0x0AC2、RSSI -43 dBm、退避 8 s、输入约 1698 token/输出约 538 token（示例单价折算 USD 0.001155） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-new-013 的版本、链接与复查周期 |

## 事实与参数记录（D10-new-013）

- **事实 1：** 图像先用模型生成结构化描述（现象/坐标/协议/异常）并人工抽检，再建文本索引。（D10-new-013）
- **事实 2：** 保留原图路径与采集条件（时基、电压档、探头衰减、采样率），避免脱离上下文误读。（D10-new-013）
- **事实 3：** 原理图 PDF 按页/网络标号建索引，元件位号与网络名可精确检索。（D10-new-013）
- **事实 4：** 涉及安全/认证的图纸标注密级并限制访问。（D10-new-013）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D10-new-013）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D10-new-013）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D10-new-013）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D10-new-013）
- **事实 9：** 索引示波器截图、逻辑分析仪与原理图 PDF，支持图像+文本联合检索：本页采用联网任务 HardFault/竞态/栈溢出作为落地对象，示例值均标注条件（D10-new-013）
- **事实 10：** 种子 1378 示例：帧长 66 B、CRC16=0x0AC2、RSSI -43 dBm、退避 8 s、输入约 1698 token/输出约 538 token（示例单价折算 USD 0.001155）（D10-new-013）

## 场景拆解与工程边界：波形/原理图多模态检索——面向RTOS…（D10-new-013）

页面 D10-new-013 面向需要交付结果的读者：核心是联网任务 HardFault/竞态/栈溢出的波形/原理图多模态检索，参数按任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… 核对，种子 1378 示例：帧长 66 B、CRC16=0x0AC2、RSSI -43 dBm、退避 8 s、输入约 1698 token/输出约 538 token（示例单价折算 USD 0.001155）。（记录 S1378-0562/1） 如果 ESP-IDF Fatal Errors 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S1378-0562/2）

在 D10-new-013 的证据表中补一行：典型故障现象：HardFault 随机出现（网络负载高时）（编号 S1378-0562）。将典型故障现象：栈溢出覆盖相邻任务列为 D10-new-013 的必填证据（编号 S1378-0562）。检查 D10-new-013 时不要漏掉：日志样例：Core 0 register dump: PC : 0x42012345 PS : 0x00060033；把它对应到编号 S1378-0562 的命令输出。

结合波形/原理图多模态检索，日志样例：Backtrace: 0x42012345:0x3fc91234 0x4200abcd:0x3fc91260；若与预期不符，按 S1378-0562 回到原始证据定位（D10-new-013）。执行波形/原理图多模态检索时注意：整理图像与采集参数元数据；最终由 D10-new-013 的清单核验（S1378-0562）。示例值核对行（D10-new-013 / S1378-0562）：66 B、CRC16=0x0AC2、-43 dBm、退避 8 s、token 1698/538、费用 USD 0.001155。

每条结论都对应 ESP-IDF Fatal Errors 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D10-new-013）。（记录 S1378-0562/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D10-new-013 记录不得只留结论。（记录 S1378-0562/4）

在 D10-new-013 的核查（编号 S1378-0562）中，保留原图路径与采集条件（时基、电压档、探头衰减、采样率），避免脱离上下文误读。（D10-new-013）。针对波形/原理图多模态检索的落地：涉及安全/认证的图纸标注密级并限制访问。（D10-new-013）；把 D10-new-013 的判定结果写入 S1378-0562。复核 D10-new-013 时逐字确认：Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D10-new-013）（S1378-0562）。本页 S1378-0562 复算样例：0x0AC2（CRC16）、66 B 载荷、-43 dBm、8 s、1698/538 token、USD 0.001155，记录于 D10-new-013。

围绕「波形/原理图多模态检索——面向RTOS 网络崩溃的操作与验收」（记录 D10-new-013），工程对象是联网任务 HardFault/竞态/栈溢出，本轮用波形/原理图多模态检索把现象、证据与验收拆成可复跑步骤，种子 1378 示例：帧长 66 B、CRC16=0x0AC2、RSSI -43 dBm、退避 8 s、输入约 1698 token/输出约 538 token（示例单价折算 USD 0.001155）。（记录 S1378-0562/5） 编号 S1378-0562（D10-new-013）的算例条件：CRC16=0x0AC2，帧长 66 B，信号 -43 dBm，重试退避 8 s，预算 1698+538 token（USD 0.001155）。本页 D10-new-013 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S1378-0562/6）

将 FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark 返回历史最小剩余栈（单位 StackType_t）。（D10-new-013） 列为 D10-new-013 的必填证据（编号 S1378-0562）。从联网任务 HardFault/竞态/栈溢出的观测点出发，种子 1378 示例：帧长 66 B、CRC16=0x0AC2、RSSI -43 dBm、退避 8 s、输入约 1698 token/输出约 538 token（示例单价折算 USD 0.001155）（D10-new-013）；D10-new-013 的复跑结果记入 S1378-0562。具体到 D10-new-013：Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED；ESP32 异常打印 PC/EXCVADDR/Backtrace。

## 关键要点（8 条）（D10-new-013）

1. **范围与完成定义。** 处理「波形/原理图多模态检索——面向RTOS 网络崩溃的操作与验收」时先固定完成定义：以 `python3 tools/vision_index.py waveforms/ --meta meta.json` 复跑并满足「描述与图像人工抽检一致」，改动范围限定在联网任务 HardFault/竞态/栈溢出，不顺手修改无关模块。记录 D10-new-013：对象联网任务 HardFault/竞态/栈溢出，方法波形/原理图多模态检索，验收命令 `python3 tools/vision_index.py waveforms/ --meta meta.json`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Fatal Errors 文档，噪声日志先裁剪并保留行号。本页输入标识 rag-waveform-multimodal，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算种子 1378 示例：帧长 66 B、CRC16=0x0AC2、RSSI -43 dBm、退避 8 s、输入约 1698 token/输出约 538 token（示例单价折算 USD 0.001155）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Fatal Errors 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D10-new-013：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D10-new-013：先执行 `python3 tools/vision_index.py waveforms/ --meta meta.json` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖描述与图像人工抽检一致与异常路径；保留 `python3 tools/vision_index.py waveforms/ --meta meta.json` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D10-new-013）：描述与图像人工抽检一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D10-new-013）：图像描述编造波形数值；次级风险丢失时基/探头衰减。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D10-new-013）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D10-new-013）：下次重跑 `python3 tools/vision_index.py waveforms/ --meta meta.json`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D10-new-013）

以下命令按联网任务 HardFault/竞态/栈溢出与波形/原理图多模态检索的路径改写后执行，输出与版本需保存到证据目录（记录 D10-new-013）。

```bash
python3 tools/vision_index.py waveforms/ --meta meta.json
pdftotext -layout schematic.pdf - | grep -n 'U1\|VBAT' | head
python3 tools/rag_eval.py --suite multimodal_eval.json
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 1378 示例：帧长 66 B、CRC16=0x0AC2、RSSI -43 dBm、退避 8 s、输入约 1698 token/输出约 538 token（示例单价折算 USD 0.001155）
sha256sum evidence_D10-new-013.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-new-013）

```json
{
  "topic": "rag-waveform-multimodal",
  "domain": "rtos-net-crash",
  "steps": [
    "整理图像与采集参数元数据。",
    "生成描述并人工抽检修正。"
  ],
  "checks": [
    "描述与图像人工抽检一致",
    "采集参数入元数据",
    "位号/网络检索命中"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D10-new-013）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「波形/原理图多模态检索——面向RTOS…」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「波形/原理图多模态检索——面向RTOS…」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「波形/原理图多模态检索——面向RTOS…」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「波形/原理图多模态检索——面向RTOS…」核对：描述与图像人工抽检一致 | 是否满足「描述与图像人工抽检一致」 | 命令 `python3 tools/vision_index.py waveforms/… | 通过 / 需复核（D10-new-013） |
| 检查维度 5 | 「波形/原理图多模态检索——面向RTOS…」核对：采集参数入元数据 | 是否满足「采集参数入元数据」 | 命令 `python3 tools/vision_index.py waveforms/… | 通过 / 需复核（D10-new-013） |

## 时间窗口与预算（D10-new-013）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1698 token / 输出约 538 token | 按示例单价折算 USD 0.001155；种子 1378 示例：帧长 66 B、CRC16=0x0AC2、RSSI -43 dBm、退避 8 s、输入约 1698 token/输出约 538 token（示例单价折算 USD 0.001155） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -43 dBm，帧长 66 B，CRC16=0x0AC2 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-new-013 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D10-new-013）

- **误区 1：** 把「图像描述编造波形数值」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-new-013）。纠正：丢失时基/探头衰减（记录 D10-new-013）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档的适用版本/章节需与联网任务 HardFault/竞态/栈溢出匹配（D10-new-013）。纠正：原理图网络名 OCR 错（记录 D10-new-013）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖丢失时基/探头衰减，必须保留失败输出与 diff（D10-new-013）。纠正：机密图纸外泄（记录 D10-new-013）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1378 示例：帧长 66 B、CRC16=0x0AC2、RSSI -43 dBm、退避 8 s、输入约 1698 token/输出约 538 token（示例单价折算 USD 0.001155） 仅作口径说明，上板需仪器与环境记录（D10-new-013）。纠正：网络回调中阻塞/递归导致栈溢出（记录 D10-new-013）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-new-013）。纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D10-new-013）。

## 核对清单（D10-new-013）

- [ ] 描述与图像人工抽检一致（D10-new-013）
- [ ] 采集参数入元数据（D10-new-013）
- [ ] 位号/网络检索命中（D10-new-013）
- [ ] 访问受控（D10-new-013）
- [ ] 24 h 压力测试 0 HardFault（D10-new-013）
- [ ] 所有任务水线 ≥25%（D10-new-013）
- [ ] 已保存 `python3 tools/vision_index.py waveforms/ --meta meta.json` 的原始输出、退出码与版本/日期（2026-12-16）（D10-new-013）
- [ ] 已核对 ESP-IDF Fatal Errors 文档的适用版本/章节并标注来源（D10-new-013）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-new-013）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-new-013）

## 延伸阅读（D10-new-013）

- 同模块关联：[r05-002-rag-register-manual-index.md](r05-002-rag-register-manual-index.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 来源与核验日期（D10-new-013）

以下来源用于「波形/原理图多模态检索——面向RTOS 网络崩溃的操作与验收」 口径核对（记录 D10-new-013），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-013）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-013）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-013）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-013）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-013）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-013）

---

**上一篇**：[以太网 PHY/RJ45 链路与 RMII场景下的RAG 评估集与指标](./r05-012-rag-eval-set.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[协议规范切块策略：RTOS 网络崩溃实战——自动化脚本与批处理](./r05-deepen-001-rag-protocol-spec-chunking-automation.md)
