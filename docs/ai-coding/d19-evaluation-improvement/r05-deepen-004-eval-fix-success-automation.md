---
title: "深化：专题：修复成功率评测（LoRaWAN）——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「 专题：修复成功率评测（LoRaWAN）」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r05-004-eval-fix-success.md"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：修复成功率评测（LoRaWAN）——自动化脚本与批处理

「深化：专题：修复成功率评测（LoRaWAN）——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-deepen-004）。本页按自动化脚本与批处理组织：验收命令为 `python3 tools/fix_eval.py --suite fixes/network --run-tests`，通过标准为「修复通过且回归全绿」，核验日期 2026-12-16；算例口径种子 9599 示例：帧长 127 B、CRC16=0xF3CF、RSSI -69 dBm、退避 16 s、输入约 1519 token/输出约 599 token（示例单价折算 USD 0.001174）。

## 本页信息卡：深化：专题：修复成功率评测…（D19-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D19-deepen-004 |
| 主题焦点 | 自动化脚本与批处理：围绕「 专题：修复成功率评测（LoRaWAN）」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-004 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D19-deepen-004 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D19-deepen-004 |
| 主验证命令 | `python3 tools/fix_eval.py --suite fixes/network --run-tests` · 记录 D19-deepen-004 |
| 验收指标 | 修复通过且回归全绿 · 记录 D19-deepen-004 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D19-deepen-004 |

## 寄存器与命令速查：深化：专题：修复成功率评测…（D19-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D19-deepen-004） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9599 示例：帧长 127 B、CRC16=0xF3CF、RSSI -69 dBm、退避 16 s、输入约 1519 token/输出约 599 token（示例单价折算 USD 0.001174） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-deepen-004 的版本、链接与复查周期 |

## 事实与参数记录（D19-deepen-004）

- **事实 1：** 成功定义：目标测试由失败变通过 + 原有测试全部通过 + 无新增静态/编译警告。（D19-deepen-004）
- **事实 2：** 记录平均尝试次数、token/耗时、人工修改行数与缺陷类型。（D19-deepen-004）
- **事实 3：** 对补丁做变异/边界测试，防止只修样例不放宽校验。（D19-deepen-004）
- **事实 4：** 失败样本分类：理解错、改错位置、引入回归、无法复现。（D19-deepen-004）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D19-deepen-004）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D19-deepen-004）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D19-deepen-004）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D19-deepen-004）
- **事实 9：** 评测 AI 对协议/驱动缺陷的补丁正确性与回归安全性：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D19-deepen-004）
- **事实 10：** 种子 9599 示例：帧长 127 B、CRC16=0xF3CF、RSSI -69 dBm、退避 16 s、输入约 1519 token/输出约 599 token（示例单价折算 USD 0.001174）（D19-deepen-004）

## 工程边界与上下文：深化：专题：修复成功率评测…（D19-deepen-004）

把「深化：专题：修复成功率评测（LoRaWAN）——自动化脚本与批处理」当作一次可复跑的小工程（D19-deepen-004）：对象 LoRa/LoRaWAN 入网与距离排错，关键约束 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，并用自动化脚本与批处理固定变量。（记录 S9599-8568/1） 关键参数包括 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，寄存器/协议字段涉及 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S9599-8568/2）

具体到 D19-deepen-004：LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D19-deepen-004）。对 D19-deepen-004 的验收而言，种子 9599 示例：帧长 127 B、CRC16=0xF3CF、RSSI -69 dBm、退避 16 s、输入约 1519 token/输出约 599 token（示例单价折算 USD 0.001174）（D19-deepen-004）；核对通过后登记 S9599-8568。复核清单第 D19-deepen-004 项：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00（编号 S9599-8568）。

在执行记录中补充：符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s，并由 D19-deepen-004 的验收清单核对（S9599-8568）。针对自动化脚本与批处理的落地：典型故障现象：OTAA join 一直失败；把 D19-deepen-004 的判定结果写入 S9599-8568。对 D19-deepen-004 的预算口径（S9599-8568）：输入 1519 token、输出 599 token、折算 USD 0.001174；伴随 0xF3CF/127 B/-69 dBm/16 s 的复算参数。

风险前置检查：只测目标用例不跑回归；同时避免放宽测试断言也算通过。两项都要写成失败注入或回归用例（补充：见「深化：专题：修复成功率评测（LoRaWAN）——自动化脚本与批处理」）。（记录 S9599-8568/3） 最终交付包含：证据包、命令记录、种子 9599 示例：帧长 127 B、CRC16=0xF3CF、RSSI -69 dBm、退避 16 s、输入约 1519 token/输出约 599 token（示例单价折算 USD 0.001174） 的预算说明、风险清单与验收签字。（记录 S9599-8568/4）

现场记录要点：典型故障现象：网关收不到 uplink；填写时附上 D19-deepen-004 与编号 S9599-8568。结合 LoRa/LoRaWAN 入网与距离排错的现场条件，日志样例：W (6500) lorawan: JoinAccept not received, retry 1；在 D19-deepen-004 中以 `python3 tools/fix_eval.py --suite fixes/network --run-tests` 复验并登记 S9599-8568。本页证据要求写明：运行代理产出补丁并自动跑测试，并据此记录 S9599-8568。编号 S9599-8568（D19-deepen-004）的算例条件：CRC16=0xF3CF，帧长 127 B，信号 -69 dBm，重试退避 16 s，预算 1519+599 token（USD 0.001174）。

阅读「深化：专题：修复成功率评测（LoRaWAN）——自动化脚本与批处理」（D19-deepen-004）前先确认 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，再按自动化脚本与批处理收集证据并运行 `python3 tools/fix_eval.py --suite fixes/network --run-tests`。（记录 S9599-8568/5） 本页 D19-deepen-004 的种子算例（S9599-8568）：帧长 127 B、CRC16=0xF3CF、RSSI -69 dBm、退避 16 s、输入约 1519 token/输出约 599 token（USD 0.001174）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：专题：修复成功率评测（LoRaWAN）——自动化脚本与批处理」）。（记录 S9599-8568/6）

复核 D19-deepen-004 时逐字确认：成功定义：目标测试由失败变通过 + 原有测试全部通过 + 无新增静态/编译警告。（D19-deepen-004）（S9599-8568）。面向 LoRa/LoRaWAN 入网与距离排错的交叉验证：对补丁做变异/边界测试，防止只修样例不放宽校验。（D19-deepen-004），与 S9599-8568 对应的日志/抓包时间窗一并归档（D19-deepen-004）。围绕 D19-deepen-004，LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D19-deepen-004）；该条对应记录编号 S9599-8568。

## 操作要点（8 条）（D19-deepen-004）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/fix_eval.py --suite fixes/network --run-tests` 的退出码/摘要，再决定是否修改配置或代码。记录 D19-deepen-004：对象 LoRa/LoRaWAN 入网与距离排错，方法自动化脚本与批处理，验收命令 `python3 tools/fix_eval.py --suite fixes/network --run-tests`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Semtech SX1276 产品页，噪声日志先裁剪并保留行号。本页输入标识 eval-fix-success-automation，来源锚点 Semtech SX1276 产品页，算例/预算种子 9599 示例：帧长 127 B、CRC16=0xF3CF、RSSI -69 dBm、退避 16 s、输入约 1519 token/输出约 599 token（示例单价折算 USD 0.001174）。
3. **事实参数与口径。** 引用官方来源 Semtech SX1276 产品页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D19-deepen-004：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/fix_eval.py --suite fixes/network --run-tests` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D19-deepen-004：先执行 `python3 tools/fix_eval.py --suite fixes/network --run-tests` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D19-deepen-004）：修复通过且回归全绿；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D19-deepen-004）：只测目标用例不跑回归；次级风险放宽测试断言也算通过。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D19-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D19-deepen-004）：下次重跑 `python3 tools/fix_eval.py --suite fixes/network --run-tests`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D19-deepen-004）

以下命令按 LoRa/LoRaWAN 入网与距离排错与自动化脚本与批处理的路径改写后执行，输出与版本需保存到证据目录（记录 D19-deepen-004）（补充：见「深化：专题：修复成功率评测（LoRaWAN）——自动化脚本与批处理」）。

```bash
python3 tools/fix_eval.py --suite fixes/network --run-tests
pytest -q && git diff --stat
ruff check . && clang-format --dry-run --Werror 2>/dev/null || true
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 9599 示例：帧长 127 B、CRC16=0xF3CF、RSSI -69 dBm、退避 16 s、输入约 1519 token/输出约 599 token（示例单价折算 USD 0.001174）
sha256sum evidence_D19-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-deepen-004）

```json
{
  "topic": "eval-fix-success",
  "domain": "lorawan",
  "steps": [
    "准备带失败测试的任务集。",
    "运行代理产出补丁并自动跑测试。"
  ],
  "checks": [
    "修复通过且回归全绿",
    "测试未被篡改",
    "成本/轮次记录"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D19-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：专题：修复成功率评测（LoRaWAN…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：专题：修复成功率评测（LoRaWAN…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：专题：修复成功率评测（LoRaWAN…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：专题：修复成功率评测（LoRaWAN…」核对：修复通过且回归全绿 | 是否满足「修复通过且回归全绿」 | 命令 `python3 tools/fix_eval.py --suite fixes… | 通过 / 需复核（D19-deepen-004） |
| 检查维度 5 | 「深化：专题：修复成功率评测（LoRaWAN…」核对：测试未被篡改 | 是否满足「测试未被篡改」 | 命令 `python3 tools/fix_eval.py --suite fixes… | 通过 / 需复核（D19-deepen-004） |

## 资源与成本口径（D19-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1519 token / 输出约 599 token | 按示例单价折算 USD 0.001174；种子 9599 示例：帧长 127 B、CRC16=0xF3CF、RSSI -69 dBm、退避 16 s、输入约 1519 token/输出约 599 token（示例单价折算 USD 0.001174） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -69 dBm，帧长 127 B，CRC16=0xF3CF | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D19-deepen-004）

- **误区 1：** 把「只测目标用例不跑回归」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-deepen-004）。纠正：放宽测试断言也算通过（记录 D19-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D19-deepen-004）。纠正：忽略编译警告（记录 D19-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖放宽测试断言也算通过，必须保留失败输出与 diff（D19-deepen-004）。纠正：失败无分类（记录 D19-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9599 示例：帧长 127 B、CRC16=0xF3CF、RSSI -69 dBm、退避 16 s、输入约 1519 token/输出约 599 token（示例单价折算 USD 0.001174） 仅作口径说明，上板需仪器与环境记录（D19-deepen-004）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D19-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-deepen-004）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D19-deepen-004）。

## 放行检查（D19-deepen-004）

- [ ] 修复通过且回归全绿（D19-deepen-004）
- [ ] 测试未被篡改（D19-deepen-004）
- [ ] 成本/轮次记录（D19-deepen-004）
- [ ] 失败分类清楚（D19-deepen-004）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D19-deepen-004）
- [ ] 连续 100 帧上报丢包 <2%（D19-deepen-004）
- [ ] 已保存 `python3 tools/fix_eval.py --suite fixes/network --run-tests` 的原始输出、退出码与版本/日期（2026-12-16）（D19-deepen-004）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D19-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-deepen-004）

## 参考与互链（D19-deepen-004）

- 基础页：[r05-004-eval-fix-success.md](r05-004-eval-fix-success.md)
- 同模块关联：[r05-deepen-003-eval-pcap-accuracy-weaknet-stress.md](r05-deepen-003-eval-pcap-accuracy-weaknet-stress.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与口径核对（D19-deepen-004）

以下来源用于「深化：专题：修复成功率评测（LoRaWAN…」 口径核对（记录 D19-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-004）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-004）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-004）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-004）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-004）

---

**上一篇**：[抓包分析准确率评测——面向BLE GATT的操作与验收——弱网与并发压测](./r05-deepen-003-eval-pcap-accuracy-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[以太网 PHY项目工具/模型横向对比指南——团队交接与知识沉淀](./r05-deepen-005-eval-tool-compare-handoff.md)
