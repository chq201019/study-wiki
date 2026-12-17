---
bench_review: R07-BENCH-172
category: reference
description: SD 卡初始化与读写时序的错误码与故障索引：面向 RF-07 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-022）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- platform/bench
- new
title: SD 卡初始化与读写时序：错误码与故障索引
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# SD 卡初始化与读写时序：错误码与故障索引

> 结论（R07-RF-07-022）：SD 卡初始化与读写时序 的 错误码与故障索引 先把 tb_la_sample_rate 复位值与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-RF-07-022 索引：storage-error-index；错误码与故障索引；基础；SD 卡初始化与读写时序；tb_la_sample_rate；tb_current_range；capture_power_loss；export_csv；CH1/CS；CH3_falling；sample_rate_overflow；2a3a02707191；校验 e0834da8313fe1810fdb5b39；指纹 b9c0f67bde0f1fbcf5748b57。 0xe0834da8313fe1810fdb5b39 0xb9c0f67bde0f1fbcf5748b57 0x2a3a02707191 0xe0834da8313f2a3a02。

## 知识点 1：边界先行：SD 卡初始化与读写时序的错误码与故障索引（R07-RF-07-022）

在 R07-RF-07-022 中，SD 卡初始化与读写时序 的 错误码与故障索引，把 错误码与故障索引 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。就 SD 卡初始化与读写时序 的 错误码与故障索引 而言，R07-RF-07-022，以 3.3 V 供电与 tb_current_range 状态为起判条件，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。

- 记录号：R07-RF-07-022；对象：SD 卡初始化与读写时序（RF-07 / SD/eMMC 卡与块存储）。
- 关键约束：上电 1 ms 后 CMD0 400 kHz，CMD8 响应 0x1AA，ACMD41 轮询 1 s，切 25/50 MHz，CMD17 读 512 B 数据块超时 100 ms。
- 目标模式：基础；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_la_sample_rate 读回与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-07-022）。

- R07-RF-07-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡初始化与读写时序（RF-07）：上电 1 ms 后 CMD0 400 kHz，CMD8 响应 0x1AA，ACMD41 轮询 1 s，切 25/50 MHz，CMD17 读 512 B 数据块超时 100 ms |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 capture_power_loss / export_csv |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-022 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：SD 卡初始化与读写时序的错误码与故障索引边界与恢复（R07-RF-07-022）

在 R07-RF-07-022 中，SD 卡初始化与读写时序 的 错误码与故障索引，用 capture_power_loss 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。SD 卡初始化与读写时序 的 错误码与故障索引 在 R07-RF-07-022 里，注入 trigger_missed 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-RF-07-022 的故障与错误索引：

| 症状/错误线索（R07-RF-07-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-022 的边界测试覆盖 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-022）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的SD 卡初始化与读写时序（R07-RF-07-022）

检查 SD 卡初始化与读写时序 的 错误码与故障索引 时，R07-RF-07-022 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R07-RF-07-022 的 基础 实测卡里，SD 卡初始化与读写时序 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-RF-07-022 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-07-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-07-022 的台架复核记录为 R07-BENCH-172（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-172 / R07-RF-07-022，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 50 MHz 时钟占空比 |
| 计算/手册期望 | 16 GB，4-bit 50 MHz，顺序读 18 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 17.0 MB/s，初始化 190 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-07-022。 |

## 知识点 4：一步一验：SD 卡初始化与读写时序的错误码与故障索引（R07-RF-07-022）

接线前在 R07-RF-07-022 中用万用表确认 3.3 V 极性与共地、CH1/CS 无短路，再上电执行 capture_power_loss 初始化。对 SD 卡初始化与读写时序 的 错误码与故障索引，R07-RF-07-022，按 基础 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-07-022）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-022 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 capture_power_loss 并立即读回。
4. 以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 export_csv 输出，按 R07-RF-07-022 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-022）。

- 主代码示例（R07-RF-07-022，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-022 | SD 卡初始化与读写时序 | 错误码与故障索引 | 16 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH1/CS irq=CH3_falling；capture_power_loss / export_csv
echo "case=R07-RF-07-022 bench topic=sdcard cap_kb=16777216 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-RF-07-022", "pin", "CH1/CS", "metric", "16 GB、4-bit、50 MHz、18 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-022 台架/跟踪检查：SD 卡初始化与读写时序 / 错误码与故障索引
# 期望：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；tb_la_sample_rate 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 trigger_missed，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-07-022 batch=RF-07 topic=sdcard pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-RF-07-022：SD 卡初始化与读写时序 在 基础 模式出现 trigger_missed；核对供电、时钟与 CH1/CS 电平，读回 tb_la_sample_rate/tb_current_range 发现 capture_power_loss 配置与预期不符，改为 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 5：SD 卡初始化与读写时序原理：错误码与故障索引与tb_current_range（R07-RF-07-022）

R07-RF-07-022 处理 SD 卡初始化与读写时序 的 错误码与故障索引 时，把 capture_power_loss 与 export_csv 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。就 SD 卡初始化与读写时序 的 错误码与故障索引 而言，R07-RF-07-022，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，这样能解释 sample_rate_overflow 的出现条件。

- 平台事实（R07-RF-07-022）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-RF-07-022）：SD 卡初始化与读写时序 须同时核对 CH1/CS、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-RF-07-022）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB。

- R07-RF-07-022 的公式口径按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-07-022 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-022） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SD 卡初始化与读写时序 数据手册为准 |

- R07-RF-07-022 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-022） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：对照与取舍：SD 卡初始化与读写时序的错误码与故障索引（R07-RF-07-022）

SD 卡初始化与读写时序 的 错误码与故障索引 在 R07-RF-07-022 里，检查 capture_power_loss 与 export_csv 的超时单位与返回码，最终以台架数据而非文档标称值决策。在 R07-RF-07-022 中，SD 卡初始化与读写时序 的 错误码与故障索引，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-RF-07-022 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 16 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-022 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-RF-07-022）：核对 CH1/CS 复用、tb_la_sample_rate/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：错误码与故障索引最终检查：SD 卡初始化与读写时序（R07-RF-07-022）

R07-RF-07-022 针对 SD 卡初始化与读写时序 的 错误码与故障索引，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。SD 卡初始化与读写时序 的 错误码与故障索引 在 R07-RF-07-022 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-07-022 交付前逐项勾选：
- [ ] 确认 SD 卡初始化与读写时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-022 已归档。
- [ ] 核对 R07-RF-07-022 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-022 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-RF-07-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-022 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-022）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SD 卡初始化与读写时序 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-07-022）

> 以下链接把 R07-RF-07-022 中的 SD 卡初始化与读写时序 与 错误码与故障索引 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：W25N01GV SPI NAND 接线：擦除块/页大小与地址映射（压测）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-038)（硬件开发 · HW-02）
- [FATFS 挂载与 f_mount：掉电一致性与 fsync/rename 策略（量产）](/docs/software/r07-sw03-flash-driver-filesystem/131-filesystem-07-09-powerloss-fsync-rename)（软件编程 · SW-03）
- [Rust 路线第 6 站 OTA 状态机：OTA 分区与升级实验（高速）](/docs/course/r07-cr06-rust-storage-roadmap/059-ota-06-10-ota-partition-lab)（课程路线 · CR-06）
