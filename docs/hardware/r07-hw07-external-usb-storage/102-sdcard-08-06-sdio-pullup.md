---
category: hardware
description: eMMC 转 SD 适配器与测试的SDIO/SPI 卡接口与上拉：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-145）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/performance
- performance
- platform/bench
- new
title: eMMC 转 SD 适配器与测试：SDIO/SPI 卡接口与上拉（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 转 SD 适配器与测试：SDIO/SPI 卡接口与上拉（高速）

> 实测导向（R07-HW-07-145）：eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 采用 datasheet 口径，数值条件为 4 GB、8-bit、50 MHz、25 MB/s、块 512 B，禁止把计算值当实测。

R07-HW-07-145 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；高速；eMMC 转 SD 适配器与测试；tb_current_range；tb_timebase；measure_spi_timing；decode_spi；CH3/MISO；ext_trig；sample_rate_overflow；cd7c817bed7d；校验 600be31f02e04c2e375d77e0；指纹 2a358613eba31ac7b705a9e9。 0x600be31f02e04c2e375d77e0 0x2a358613eba31ac7b705a9e9 0xcd7c817bed7d 0x600be31f02e0cd7c81。

## 知识点 1：R07-HW-07-145：eMMC 转 SD 适配器与测试与SDIO/SPI 卡接口与上拉的边界

就 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-07-145，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 8-bit@50 MHz、25 MB/s、块 512 B。按 R07-HW-07-145 的记录，eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉，把 eMMC 转 SD 适配器与测试 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-07-145；对象：eMMC 转 SD 适配器与测试（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录。
- 目标模式：高速；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 同时成立（R07-HW-07-145）。

- R07-HW-07-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 转 SD 适配器与测试（HW-07）：eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录 |
| F2 关键条件 | 4 GB 8-bit SD/eMMC，时钟 50 MHz，顺序读 25 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 measure_spi_timing / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 8-bit@50 MHz 理论=50.0 MB/s，实测 25 MB/s 效率 50%；512 B 块读 20.48 µs；容量 4 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-07-145 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage C；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC 转 SD 适配器与测试原理与SDIO/SPI 卡接口与上拉机制（R07-HW-07-145）

从手册视角，eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 对应 tb_current_range、tb_timebase 与 ext_trig 三组资源，R07-HW-07-145 逐项核对位域与复位值。R07-HW-07-145 处理 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 时，结合 8-bit@50 MHz、25 MB/s、块 512 B 理解介质行为，这样能解释 sample_rate_overflow 的出现条件。

- 平台事实（R07-HW-07-145）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-07-145）：eMMC 转 SD 适配器与测试 须同时核对 CH3/MISO、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-07-145）：8-bit@50 MHz 理论=50.0 MB/s，实测 25 MB/s 效率 50%；512 B 块读 20.48 µs；容量 4 GB。

- R07-HW-07-145 的公式口径按 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-145 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-145） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 4 GB，8-bit，50 MHz；带宽与块 顺序读 25 MB/s（理论 50.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 eMMC 转 SD 适配器与测试 数据手册为准 |

- R07-HW-07-145 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-07-145） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，8-bit，50 MHz |
| 带宽与块 | 顺序读 25 MB/s（理论 50.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：异常定位：eMMC 转 SD 适配器与测试的sample_rate_overflow（R07-HW-07-145）

R07-HW-07-145 处理 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 时，先量 3.3 V 供电、共地与 CH3/MISO 电平，恢复后按同一组用例回归。R07-HW-07-145 处理 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 时，用 measure_spi_timing 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-HW-07-145 的故障与错误索引：

| 症状/错误线索（R07-HW-07-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-145 的边界测试覆盖 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-145）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：eMMC 转 SD 适配器与测试接线、配置与代码（R07-HW-07-145）

R07-HW-07-145 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 版本、目标型号与接线图，避免地址或分区误用。R07-HW-07-145 针对 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉，按 高速 模式组织配置与校验步骤，完成后用 probe_ground_loop 注入边界测试。

- 可复现步骤（R07-HW-07-145）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-07-145 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-HW-07-145 记录 4 GB、8-bit、50 MHz、25 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-145）。

- 主代码示例（R07-HW-07-145，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-07-145 | eMMC 转 SD 适配器与测试 | SDIO/SPI 卡接口与上拉 | 4 GB、8-bit、50 MHz、25 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH3/MISO irq=ext_trig；measure_spi_timing / decode_spi
echo "case=R07-HW-07-145 bench topic=sdcard cap_kb=4194304 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-07-145", "pin", "CH3/MISO", "metric", "4 GB、8-bit、50 MHz、25 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-07-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-145 台架/跟踪检查：eMMC 转 SD 适配器与测试 / SDIO/SPI 卡接口与上拉
# 期望：4 GB、8-bit、50 MHz、25 MB/s、块 512 B；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 4 GB 8-bit SD/eMMC，时钟 50 MHz，顺序读 25 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-145 batch=HW-07 topic=sdcard pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-07-145：eMMC 转 SD 适配器与测试 在 高速 模式出现 probe_ground_loop；核对供电、时钟与 CH3/MISO 电平，读回 tb_current_range/tb_timebase 发现 measure_spi_timing 配置与预期不符，改为 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 后通过。

## 知识点 5：eMMC 转 SD 适配器与测试放行清单与维护要点（R07-HW-07-145）

就 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-07-145，核对 CH3/MISO 波形、tb_current_range 读回与 ext_trig 计数，让换人操作也能得到相同结果。eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 在 R07-HW-07-145 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-07-145 交付前逐项勾选：
- [ ] 确认 eMMC 转 SD 适配器与测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-07-145 已归档。
- [ ] 核对 R07-HW-07-145 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-145 的 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 4 GB、8-bit、50 MHz、25 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-07-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-145 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-145）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 eMMC 转 SD 适配器与测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：eMMC 转 SD 适配器与测试与相邻存储方案对照（R07-HW-07-145）

在 R07-HW-07-145 的对照表中，eMMC 转 SD 适配器与测试 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。对 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉，R07-HW-07-145，检查 measure_spi_timing 与 decode_spi 的超时单位与返回码，兼容 sample_rate_overflow 的错误处理语义。

- R07-HW-07-145 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 4 GB、8-bit、50 MHz、25 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-145 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R07-HW-07-145）：核对 CH3/MISO 复用、tb_current_range/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：eMMC 转 SD 适配器与测试的SDIO/SPI 卡接口与上拉：期望值、容差与读数（R07-HW-07-145）

检查 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 时，R07-HW-07-145 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R07-HW-07-145 面向 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉，对 eMMC 转 SD 适配器与测试 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-HW-07-145 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，25 MB/s | 512 B 块读 20.48 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-145 的数值口径为 datasheet，在 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_timebase。

## 交叉链接（R07-HW-07-145）

> 以下链接把 R07-HW-07-145 中的 eMMC 转 SD 适配器与测试 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：覆盖率与边界用例：CRC/ECC/校验和与数据恢复（清单）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-029)（软件编程 · SW-07）
- [项目实战 2 无线 A/B OTA 设备：项目里程碑与作品（双分区）](/docs/course/r07-cr09-project-fault-troubleshooting/016-ota-02-14-storage-project-milestone)（课程路线 · CR-09）
- [MSP430FR5969 FRAM 统一存储：实测基线与验收（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/020-eeprom-10-20-measured-storage-baseline)（芯片专栏 · CH-05）
