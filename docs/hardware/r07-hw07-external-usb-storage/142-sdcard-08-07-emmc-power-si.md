---
category: hardware
description: eMMC 转 SD 适配器与测试的eMMC 供电去耦与信号完整性：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-185）。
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
- topic/partition
- partition
- topic/performance
- performance
- topic/emc
- emc
- platform/bench
- new
title: eMMC 转 SD 适配器与测试：eMMC 供电去耦与信号完整性（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# eMMC 转 SD 适配器与测试：eMMC 供电去耦与信号完整性（双分区）

> 范围声明：R07-HW-07-185 只覆盖 eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性，寄存器、引脚与存储参数按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 文档 2026-12-17 口径列出。

R07-HW-07-185 索引：emmc-power-si；eMMC 供电去耦与信号完整性；双分区；eMMC 转 SD 适配器与测试；tb_scope_bw；tb_current_range；export_csv；decode_spi；CH2/SCK；CH1_rising；sample_rate_overflow；49cf913754f0；校验 e745da53e005995a59d25e6e；指纹 46a917e606f6ffcf74498394。 0xe745da53e005995a59d25e6e 0x46a917e606f6ffcf74498394 0x49cf913754f0 0xe745da53e00549cf91。

## 知识点 1：eMMC 转 SD 适配器与测试的eMMC 供电去耦与信号完整性：双分区适用条件（R07-HW-07-185）

R07-HW-07-185 面向 eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。对 eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性，R07-HW-07-185 先把 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-HW-07-185；对象：eMMC 转 SD 适配器与测试（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录。
- 目标模式：双分区；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_scope_bw 读回与 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 同时成立（R07-HW-07-185）。

- R07-HW-07-185 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 转 SD 适配器与测试（HW-07）：eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录 |
| F2 关键条件 | 4 GB 8-bit SD/eMMC，时钟 50 MHz，顺序读 25 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_scope_bw 与 tb_current_range；接口调用 export_csv / decode_spi |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 8-bit@50 MHz 理论=50.0 MB/s，实测 25 MB/s 效率 50%；512 B 块读 20.48 µs；容量 4 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-07-185 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage C；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：eMMC 转 SD 适配器与测试的eMMC 供电去耦与信号完整性数据表与误差（R07-HW-07-185）

按 R07-HW-07-185 的记录，eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。测 eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性 时，R07-HW-07-185 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-HW-07-185 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-185） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，25 MB/s | 512 B 块读 20.48 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-185 的数值口径为 calculated，在 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_current_range。

## 知识点 3：eMMC 转 SD 适配器与测试的双分区证据链与复盘（R07-HW-07-185）

eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性 在 R07-HW-07-185 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。维护建议（R07-HW-07-185）：为 eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性 建立月度回归，覆盖 sample_rate_overflow、trigger_missed 与 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 三类回归项。

- R07-HW-07-185 交付前逐项勾选：
- [ ] 确认 eMMC 转 SD 适配器与测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-07-185 已归档。
- [ ] 核对 R07-HW-07-185 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_current_range，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-185 的 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 4 GB、8-bit、50 MHz、25 MB/s、块 512 B。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-07-185 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-185 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-185）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 eMMC 转 SD 适配器与测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：eMMC 转 SD 适配器与测试的双分区实现与代码（R07-HW-07-185）

R07-HW-07-185 面向 eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。就 eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性 而言，R07-HW-07-185，把块大小 512 B 与页 256 B 对齐，完成后用 trigger_missed 注入边界测试。

- 可复现步骤（R07-HW-07-185）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-07-185 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_current_range，调用 export_csv 并立即读回。
4. 以 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 decode_spi 输出，按 R07-HW-07-185 记录 4 GB、8-bit、50 MHz、25 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-185）。

- 主代码示例（R07-HW-07-185，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-07-185 | eMMC 转 SD 适配器与测试 | eMMC 供电去耦与信号完整性 | 4 GB、8-bit、50 MHz、25 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_current_range pin=CH2/SCK irq=CH1_rising；export_csv / decode_spi
echo "case=R07-HW-07-185 bench topic=sdcard cap_kb=4194304 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-07-185", "pin", "CH2/SCK", "metric", "4 GB、8-bit、50 MHz、25 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-07-185，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-185 台架/跟踪检查：eMMC 转 SD 适配器与测试 / eMMC 供电去耦与信号完整性
# 期望：4 GB、8-bit、50 MHz、25 MB/s、块 512 B；tb_scope_bw 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 trigger_missed，再记录 4 GB 8-bit SD/eMMC，时钟 50 MHz，顺序读 25 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-185 batch=HW-07 topic=sdcard pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-07-185：双分区 验证中 eMMC 转 SD 适配器与测试 触发“sample_rate_overflow”；现场先量 3.3 V 与 CH2/SCK，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH1_rising 与日志，读回 tb_scope_bw 发现配置位未生效，修正后恢复 4 GB、8-bit、50 MHz、25 MB/s、块 512 B。

## 知识点 5：eMMC 转 SD 适配器与测试在寿命、速率与掉电间的权衡（R07-HW-07-185）

在 R07-HW-07-185 中，eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性，用同一组 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 用例做移植回归，把差异写入迁移检查表。就 eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性 而言，R07-HW-07-185，评估 双分区 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-HW-07-185 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-185） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 4 GB、8-bit、50 MHz、25 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-185 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-HW-07-185）：核对 CH2/SCK 复用、tb_scope_bw/tb_current_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：eMMC 转 SD 适配器与测试原理与eMMC 供电去耦与信号完整性机制（R07-HW-07-185）

从机制看，逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%；这解释了 R07-HW-07-185 中 eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性 为何要同时核对 tb_scope_bw 与 tb_current_range。从误差预算看，R07-HW-07-185 将 eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-HW-07-185）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-07-185）：eMMC 转 SD 适配器与测试 须同时核对 CH2/SCK、tb_scope_bw 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-07-185）：8-bit@50 MHz 理论=50.0 MB/s，实测 25 MB/s 效率 50%；512 B 块读 20.48 µs；容量 4 GB。

- R07-HW-07-185 的公式口径按 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-185 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-185） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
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

- R07-HW-07-185 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-07-185） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，8-bit，50 MHz |
| 带宽与块 | 顺序读 25 MB/s（理论 50.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：从CH1_rising查eMMC 转 SD 适配器与测试的eMMC 供电去耦与信号完整性异常（R07-HW-07-185）

eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性 在 R07-HW-07-185 里，先量 3.3 V 供电、共地与 CH2/SCK 电平，避免反复复位掩盖根因。就 eMMC 转 SD 适配器与测试 的 eMMC 供电去耦与信号完整性 而言，R07-HW-07-185，对比正常与失败现场的 tb_scope_bw 读回，确认 CH1_rising 计数与事件数一致。

- R07-HW-07-185 的故障与错误索引：

| 症状/错误线索（R07-HW-07-185） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH2/SCK 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-185 的边界测试覆盖 4 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-185）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R07-HW-07-185）

> 以下链接把 R07-HW-07-185 中的 eMMC 转 SD 适配器与测试 与 eMMC 供电去耦与信号完整性 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：OTA 回滚与防变砖：固件打包/签名/差分工具（对照）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-031)（软件编程 · SW-05）
- [Rust 路线第 6 站 OTA 状态机：页/扇区/块边界实验（坏块）](/docs/course/r07-cr06-rust-storage-roadmap/071-ota-06-06-page-sector-lab)（课程路线 · CR-06）
- [STM32WL LoRa 存储与 OTA：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch01-stm32-storage/065-ota-12-06-partition-dualbank-map)（芯片专栏 · CH-01）
