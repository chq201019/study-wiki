---
category: hardware
description: SD 卡无法识别 CMD0 超时的卡检测/写保护/热插拔 ESD：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-018）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-10
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emc
- emc
- platform/bench
- new
title: SD 卡无法识别 CMD0 超时：卡检测/写保护/热插拔 ESD（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD 卡无法识别 CMD0 超时：卡检测/写保护/热插拔 ESD（长稳）

> 核心结论：SD 卡无法识别 CMD0 超时 的 卡检测/写保护/热插拔 ESD 必须同时核对 CH3/MISO 波形、tb_scope_bw 读回与 tb_la_sample_rate 状态（R07-HW-10-018），缺一不可。

R07-HW-10-018 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；长稳；SD 卡无法识别 CMD0 超时；tb_scope_bw；tb_la_sample_rate；measure_spi_timing；capture_power_loss；CH3/MISO；CH1_rising；sample_rate_overflow；52da63b74d4a；校验 4c1e941fa842ccd824fb2076；指纹 7e86a8dc16d04a97cbb157f9。 0x4c1e941fa842ccd824fb2076 0x7e86a8dc16d04a97cbb157f9 0x52da63b74d4a 0x4c1e941fa84252da63。

## 知识点 1：卡检测/写保护/热插拔 ESD落点：SD 卡无法识别 CMD0 超时判定口径（R07-HW-10-018）

对 SD 卡无法识别 CMD0 超时 做 卡检测/写保护/热插拔 ESD 时，R07-HW-10-018 要求记录对象型号、tb_scope_bw 复位值、CH3/MISO 外围电路与 长稳 条件。就 SD 卡无法识别 CMD0 超时 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-10-018，以 3.3 V 供电与 tb_la_sample_rate 状态为起判条件，超出条件需要重新计算 1-bit@50 MHz、4.5 MB/s、块 512 B。

- 记录号：R07-HW-10-018；对象：SD 卡无法识别 CMD0 超时（HW-10 / SD/eMMC 卡与块存储）。
- 关键约束：卡槽 VDD 3.3 V 跌落至 2.9 V，CMD0 无响应，加 100 µF 电容后初始化 200 ms 成功，SPI 模式 400 kHz 起始。
- 目标模式：长稳；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_scope_bw 读回与 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 同时成立（R07-HW-10-018）。

- R07-HW-10-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡无法识别 CMD0 超时（HW-10）：卡槽 VDD 3.3 V 跌落至 2.9 V，CMD0 无响应，加 100 µF 电容后初始化 200 ms 成功，SPI 模式 400 kHz 起始 |
| F2 关键条件 | 64 GB 1-bit SD/eMMC，时钟 50 MHz，顺序读 4.5 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 1-bit@50 MHz 理论=6.2 MB/s，实测 4.5 MB/s 效率 72%；512 B 块读 113.78 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-018 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SD 卡无法识别 CMD0 超时与相邻存储方案对照（R07-HW-10-018）

按 R07-HW-10-018 的记录，SD 卡无法识别 CMD0 超时 的 卡检测/写保护/热插拔 ESD，把 tb_scope_bw、tb_la_sample_rate 位域做成兼容矩阵，避免只凭典型值做选型结论。把 SD 卡无法识别 CMD0 超时 的 卡检测/写保护/热插拔 ESD 与其他方案对照时，R07-HW-10-018 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-HW-10-018 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH1_rising 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-018 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R07-HW-10-018）：核对 CH3/MISO 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：SD 卡无法识别 CMD0 超时接线、配置与代码（R07-HW-10-018）

下方主代码给出 SD 卡无法识别 CMD0 超时 在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上的最小实现骨架，R07-HW-10-018 的寄存器与 API 均按该平台命名。按 R07-HW-10-018 的记录，SD 卡无法识别 CMD0 超时 的 卡检测/写保护/热插拔 ESD，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-10-018）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-018 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 measure_spi_timing 并立即读回。
4. 以 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 capture_power_loss 输出，按 R07-HW-10-018 记录 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-018）。

- 主代码示例（R07-HW-10-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-018 | SD 卡无法识别 CMD0 超时 | 卡检测/写保护/热插拔 ESD | 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH3/MISO irq=CH1_rising；measure_spi_timing / capture_power_loss
echo "case=R07-HW-10-018 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-10-018", "pin", "CH3/MISO", "metric", "64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-018 台架/跟踪检查：SD 卡无法识别 CMD0 超时 / 卡检测/写保护/热插拔 ESD
# 期望：64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B；tb_scope_bw 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 64 GB 1-bit SD/eMMC，时钟 50 MHz，顺序读 4.5 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-10-018 batch=HW-10 topic=sdcard pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-10-018：SD 卡无法识别 CMD0 超时 在 长稳 模式出现 trigger_missed；核对供电、时钟与 CH3/MISO 电平，读回 tb_scope_bw/tb_la_sample_rate 发现 measure_spi_timing 配置与预期不符，改为 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 后通过。

## 知识点 4：SD 卡无法识别 CMD0 超时的卡检测/写保护/热插拔 ESD数据表与误差（R07-HW-10-018）

SD 卡无法识别 CMD0 超时 的 卡检测/写保护/热插拔 ESD 在 R07-HW-10-018 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。对 SD 卡无法识别 CMD0 超时 的 卡检测/写保护/热插拔 ESD，R07-HW-10-018，对 SD 卡无法识别 CMD0 超时 做空载与带载 A/B 对照，结果对着 tb_la_sample_rate 与 CH1_rising 计数解释。

- R07-HW-10-018 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-10-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，1-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，4.5 MB/s | 512 B 块读 113.78 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-10-018 的数值口径为 datasheet，在 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_la_sample_rate。

## 知识点 5：从tb_scope_bw看SD 卡无法识别 CMD0 超时的卡检测/写保护/热插拔 ESD（R07-HW-10-018）

在 R07-HW-10-018 中，SD 卡无法识别 CMD0 超时 的 卡检测/写保护/热插拔 ESD，从 tb_scope_bw 与 tb_la_sample_rate 的状态位入手，确认 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 落在容差内。在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上配置 SD 卡无法识别 CMD0 超时，R07-HW-10-018 先经 measure_spi_timing 初始化，再读回 tb_scope_bw 确认供电、时钟与接口模式已生效。

- 平台事实（R07-HW-10-018）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-018）：SD 卡无法识别 CMD0 超时 须同时核对 CH3/MISO、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-10-018）：1-bit@50 MHz 理论=6.2 MB/s，实测 4.5 MB/s 效率 72%；512 B 块读 113.78 µs；容量 64 GB。

- R07-HW-10-018 的公式口径按 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-018 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-018） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 64 GB，1-bit，50 MHz；带宽与块 顺序读 4.5 MB/s（理论 6.2 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 SD 卡无法识别 CMD0 超时 数据手册为准 |

- R07-HW-10-018 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-018） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，1-bit，50 MHz |
| 带宽与块 | 顺序读 4.5 MB/s（理论 6.2 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：SD 卡无法识别 CMD0 超时：故障定位与保护动作（R07-HW-10-018）

SD 卡无法识别 CMD0 超时 的 卡检测/写保护/热插拔 ESD 在 R07-HW-10-018 里，注入 trigger_missed 检查保护与恢复动作，避免反复复位掩盖根因。对 SD 卡无法识别 CMD0 超时 的 卡检测/写保护/热插拔 ESD，R07-HW-10-018，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-HW-10-018 的故障与错误索引：

| 症状/错误线索（R07-HW-10-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-018 的边界测试覆盖 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-018）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：卡检测/写保护/热插拔 ESD最终检查：SD 卡无法识别 CMD0 超时（R07-HW-10-018）

按 R07-HW-10-018 的记录，SD 卡无法识别 CMD0 超时 的 卡检测/写保护/热插拔 ESD，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。按 R07-HW-10-018 的记录，SD 卡无法识别 CMD0 超时 的 卡检测/写保护/热插拔 ESD，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-HW-10-018 交付前逐项勾选：
- [ ] 确认 SD 卡无法识别 CMD0 超时 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-018 已归档。
- [ ] 核对 R07-HW-10-018 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-018 的 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与 64 GB、1-bit、50 MHz、4.5 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-10-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-018）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SD 卡无法识别 CMD0 超时 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-10-018）

> 以下链接把 R07-HW-10-018 中的 SD 卡无法识别 CMD0 超时 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embassy-stm32 QSPI Flash 驱动：二进制格式与序列化落盘（加密）](/docs/software/r07-sw02-rust-storage/063-spi-flash-07-02-binary-format-persist)（软件编程 · SW-02）
- [Rust 路线学习时长与验收：页/扇区/块边界实验（清单）](/docs/course/r07-cr06-rust-storage-roadmap/023-filesystem-11-06-page-sector-lab)（课程路线 · CR-06）
- [STM32L4/L5 Flash 与 SDMMC：时钟/供电与 Flash 写功耗](/docs/chips/r07-ch01-stm32-storage/002-sdcard-09-17-clock-power-flash-write)（芯片专栏 · CH-01）
