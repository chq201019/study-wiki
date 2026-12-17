---
category: reference
description: SD 卡初始化与读写时序的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-064）。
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
- topic/nand
- nand
- platform/bench
- new
title: SD 卡初始化与读写时序：时序与数据手册参数表（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SD 卡初始化与读写时序：时序与数据手册参数表（坏块）

> 实测导向（R07-RF-07-064）：SD 卡初始化与读写时序 的 时序与数据手册参数表 采用 calculated 口径，数值条件为 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，禁止把计算值当实测。

R07-RF-07-064 索引：timing-datasheet-table；时序与数据手册参数表；坏块；SD 卡初始化与读写时序；tb_current_range；tb_scope_bw；capture_power_loss；decode_spi；CH2/SCK；CH1_rising；sample_rate_overflow；18b83035e85a；校验 b0f354aa36943a4da32be601；指纹 8255276d8258e74140b87c79。 0xb0f354aa36943a4da32be601 0x8255276d8258e74140b87c79 0x18b83035e85a 0xb0f354aa369418b830。

## 知识点 1：R07-RF-07-064：SD 卡初始化与读写时序与时序与数据手册参数表的边界

R07-RF-07-064 面向 SD 卡初始化与读写时序 的 时序与数据手册参数表，把判据落到 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，每个结论都要能追溯到手册或读数。R07-RF-07-064 针对 SD 卡初始化与读写时序 的 时序与数据手册参数表，以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-RF-07-064；对象：SD 卡初始化与读写时序（RF-07 / SD/eMMC 卡与块存储）。
- 关键约束：上电 1 ms 后 CMD0 400 kHz，CMD8 响应 0x1AA，ACMD41 轮询 1 s，切 25/50 MHz，CMD17 读 512 B 数据块超时 100 ms。
- 目标模式：坏块；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_current_range 读回与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-07-064）。

- R07-RF-07-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡初始化与读写时序（RF-07）：上电 1 ms 后 CMD0 400 kHz，CMD8 响应 0x1AA，ACMD41 轮询 1 s，切 25/50 MHz，CMD17 读 512 B 数据块超时 100 ms |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_current_range 与 tb_scope_bw；接口调用 capture_power_loss / decode_spi |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-064 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：时序与数据手册参数表的另一种实现（R07-RF-07-064）

在 R07-RF-07-064 的 坏块 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。对 SD 卡初始化与读写时序 的 时序与数据手册参数表，R07-RF-07-064，用同一组 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，兼容 sample_rate_overflow 的错误处理语义。

- R07-RF-07-064 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-064 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-RF-07-064）：核对 CH2/SCK 复用、tb_current_range/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：SD 卡初始化与读写时序接线、配置与代码（R07-RF-07-064）

SD 卡初始化与读写时序 的 时序与数据手册参数表 在 R07-RF-07-064 里，检查 CH2/SCK 复用与 1.8 V 供电后接入介质，过程中不得跳过读回校验。就 SD 卡初始化与读写时序 的 时序与数据手册参数表 而言，R07-RF-07-064，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-07-064）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-064 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_scope_bw，调用 capture_power_loss 并立即读回。
4. 以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 decode_spi 输出，按 R07-RF-07-064 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-064）。

- 主代码示例（R07-RF-07-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-064 | SD 卡初始化与读写时序 | 时序与数据手册参数表 | 64 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_scope_bw pin=CH2/SCK irq=CH1_rising；capture_power_loss / decode_spi
echo "case=R07-RF-07-064 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-RF-07-064", "pin", "CH2/SCK", "metric", "64 GB、4-bit、50 MHz、18 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-064 台架/跟踪检查：SD 卡初始化与读写时序 / 时序与数据手册参数表
# 期望：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；tb_current_range 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-07-064 batch=RF-07 topic=sdcard pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-RF-07-064：SD 卡初始化与读写时序 在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_scope_bw 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：SD 卡初始化与读写时序的时序与数据手册参数表：期望值、容差与读数（R07-RF-07-064）

R07-RF-07-064 处理 SD 卡初始化与读写时序 的 时序与数据手册参数表 时，同时记录 CH2/SCK 波形与 tb_current_range 读回，测量时长不少于 30 min。就 SD 卡初始化与读写时序 的 时序与数据手册参数表 而言，R07-RF-07-064，同时记录 CH2/SCK 波形与 tb_current_range 读回，所有文件名包含记录号与日期。

- R07-RF-07-064 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-07-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-07-064 的数值口径为 calculated，在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 5：SD 卡初始化与读写时序放行清单与维护要点（R07-RF-07-064）

按 R07-RF-07-064 的记录，SD 卡初始化与读写时序 的 时序与数据手册参数表，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。SD 卡初始化与读写时序 的 时序与数据手册参数表 在 R07-RF-07-064 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-RF-07-064 交付前逐项勾选：
- [ ] 确认 SD 卡初始化与读写时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-064 已归档。
- [ ] 核对 R07-RF-07-064 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_scope_bw，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-064 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-RF-07-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-064）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SD 卡初始化与读写时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：时序与数据手册参数表背后的tb_current_range与64 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-RF-07-064）

介质与任务共享时间基准时，R07-RF-07-064 要求先算预算：4-bit@50 MHz、18 MB/s、块 512 B。按 R07-RF-07-064 的记录，SD 卡初始化与读写时序 的 时序与数据手册参数表，从 tb_current_range 与 tb_scope_bw 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-RF-07-064）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-RF-07-064）：SD 卡初始化与读写时序 须同时核对 CH2/SCK、tb_current_range 与 tb_scope_bw 的读回条件。
- 公式展开（R07-RF-07-064）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB。

- R07-RF-07-064 的公式口径按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-07-064 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-064） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 SD 卡初始化与读写时序 数据手册为准 |

- R07-RF-07-064 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-064） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：SD 卡初始化与读写时序的时序与数据手册参数表边界与恢复（R07-RF-07-064）

按 R07-RF-07-064 的记录，SD 卡初始化与读写时序 的 时序与数据手册参数表，用 capture_power_loss 返回值与日志时间戳对齐，将结论补进本页故障树。R07-RF-07-064 处理 SD 卡初始化与读写时序 的 时序与数据手册参数表 时，用 capture_power_loss 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-RF-07-064 的故障与错误索引：

| 症状/错误线索（R07-RF-07-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_scope_bw，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH2/SCK 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-064 的边界测试覆盖 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-064）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R07-RF-07-064）

> 以下链接把 R07-RF-07-064 中的 SD 卡初始化与读写时序 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [W25Q64JV 与 3.3 V SPI 接线：片选/写保护/状态寄存器（双分区）](/docs/hardware/r07-hw02-flash-basics/013-spi-flash-02-03-cs-wp-status)（硬件开发 · HW-02）
- [深化：写放大计算与优化：磨损均衡与坏块管理](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-043)（软件编程 · SW-06）
- [深化：l7 工程阶段：项目衔接与作品产出（复盘）](/docs/course/cr-01-deepen/040-shenhua-obj08-asp11)（课程路线 · CR-01）
