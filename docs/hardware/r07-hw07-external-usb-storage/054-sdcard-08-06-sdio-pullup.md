---
category: hardware
description: eMMC 转 SD 适配器与测试的SDIO/SPI 卡接口与上拉：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-097）。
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
title: eMMC 转 SD 适配器与测试：SDIO/SPI 卡接口与上拉（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 转 SD 适配器与测试：SDIO/SPI 卡接口与上拉（清单）

> 工程提醒：R07-HW-07-097 要求同时留存固件/SDK 版本、64 GB、8-bit、50 MHz、25 MB/s、块 512 B 设置与 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 的测量证据。

R07-HW-07-097 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；清单；eMMC 转 SD 适配器与测试；tb_la_sample_rate；tb_scope_bw；export_csv；capture_power_loss；CH2/SCK；CH3_falling；sample_rate_overflow；88406dfaab86；校验 65de3a94e4eaea917752cb0f；指纹 187d46bc9d15bf173902ca5f。 0x65de3a94e4eaea917752cb0f 0x187d46bc9d15bf173902ca5f 0x88406dfaab86 0x65de3a94e4ea88406d。

## 知识点 1：eMMC 转 SD 适配器与测试：清单场景下的SDIO/SPI 卡接口与上拉结论（R07-HW-07-097）

R07-HW-07-097 处理 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 时，把 eMMC 转 SD 适配器与测试 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 8-bit@50 MHz、25 MB/s、块 512 B。eMMC 转 SD 适配器与测试 在 R07-HW-07-097 里的关键约束是 eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录；该约束决定了 SDIO/SPI 卡接口与上拉 的可行边界与测量方法。

- 记录号：R07-HW-07-097；对象：eMMC 转 SD 适配器与测试（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录。
- 目标模式：清单；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 同时成立（R07-HW-07-097）。

- R07-HW-07-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 转 SD 适配器与测试（HW-07）：eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录 |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 50 MHz，顺序读 25 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_scope_bw；接口调用 export_csv / capture_power_loss |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 8-bit@50 MHz 理论=50.0 MB/s，实测 25 MB/s 效率 50%；512 B 块读 20.48 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-07-097 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage C；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：eMMC 转 SD 适配器与测试的SDIO/SPI 卡接口与上拉（R07-HW-07-097）

在 R07-HW-07-097 中，eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉，结合 8-bit@50 MHz、25 MB/s、块 512 B 理解介质行为，必要时回退到最小读写验证。就 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-07-097，把 eMMC 153 FBGA 转 SD 卡座测试板，1.8/3.3 V 跳线，CMD/DAT 上拉 10 kΩ，50 MHz 读 25 MB/s，用于量产烧录 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-07-097）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-07-097）：eMMC 转 SD 适配器与测试 须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-07-097）：8-bit@50 MHz 理论=50.0 MB/s，实测 25 MB/s 效率 50%；512 B 块读 20.48 µs；容量 64 GB。

- R07-HW-07-097 的公式口径按 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-097 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-097） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 64 GB，8-bit，50 MHz；带宽与块 顺序读 25 MB/s（理论 50.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 eMMC 转 SD 适配器与测试 数据手册为准 |

- R07-HW-07-097 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-07-097） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，50 MHz |
| 带宽与块 | 顺序读 25 MB/s（理论 50.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：eMMC 转 SD 适配器与测试的SDIO/SPI 卡接口与上拉数据表与误差（R07-HW-07-097）

测量 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 前，R07-HW-07-097 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R07-HW-07-097 中，eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉，同时记录 CH2/SCK 波形与 tb_la_sample_rate 读回，与基线表逐项核对后再签字。

- R07-HW-07-097 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，25 MB/s | 512 B 块读 20.48 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-097 的数值口径为 datasheet，在 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 4：eMMC 转 SD 适配器与测试在寿命、速率与掉电间的权衡（R07-HW-07-097）

在 R07-HW-07-097 中，eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉，用同一组 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 用例做移植回归，条件变化后重新核算余量。就 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-07-097，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。

- R07-HW-07-097 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、8-bit、50 MHz、25 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-097 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-HW-07-097）：核对 CH2/SCK 复用、tb_la_sample_rate/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：eMMC 转 SD 适配器与测试的SDIO/SPI 卡接口与上拉（R07-HW-07-097）

接线前在 R07-HW-07-097 中用万用表确认 3.3 V 极性与共地、CH2/SCK 无短路，再上电执行 export_csv 初始化。R07-HW-07-097 处理 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 时，按 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 写入 tb_la_sample_rate 与 tb_scope_bw，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-07-097）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-07-097 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 capture_power_loss 输出，按 R07-HW-07-097 记录 64 GB、8-bit、50 MHz、25 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-097）。

- 主代码示例（R07-HW-07-097，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-07-097 | eMMC 转 SD 适配器与测试 | SDIO/SPI 卡接口与上拉 | 64 GB、8-bit、50 MHz、25 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_scope_bw pin=CH2/SCK irq=CH3_falling；export_csv / capture_power_loss
echo "case=R07-HW-07-097 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-07-097", "pin", "CH2/SCK", "metric", "64 GB、8-bit、50 MHz、25 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-07-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-097 台架/跟踪检查：eMMC 转 SD 适配器与测试 / SDIO/SPI 卡接口与上拉
# 期望：64 GB、8-bit、50 MHz、25 MB/s、块 512 B；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 64 GB 8-bit SD/eMMC，时钟 50 MHz，顺序读 25 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-097 batch=HW-07 topic=sdcard pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-07-097：eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 出现 sample_rate_overflow，复现条件 64 GB、8-bit、50 MHz、25 MB/s、块 512 B；保存 tb_scope_bw 状态与 CH2/SCK 波形后排除外围，确认 export_csv 返回值被忽略，补错误检查后通过。

## 知识点 6：eMMC 转 SD 适配器与测试的清单证据链与复盘（R07-HW-07-097）

R07-HW-07-097 针对 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉，确认冷启动 100 次无失败，交接时同时移交测试脚本。就 eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-07-097，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-07-097 交付前逐项勾选：
- [ ] 确认 eMMC 转 SD 适配器与测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-07-097 已归档。
- [ ] 核对 R07-HW-07-097 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_scope_bw，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-097 的 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 64 GB、8-bit、50 MHz、25 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-07-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-097 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-097）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 eMMC 转 SD 适配器与测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：eMMC 转 SD 适配器与测试故障树与SDIO/SPI 卡接口与上拉错误码（R07-HW-07-097）

在 R07-HW-07-097 的故障树中，eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。按 R07-HW-07-097 的记录，eMMC 转 SD 适配器与测试 的 SDIO/SPI 卡接口与上拉，注入 trigger_missed 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-07-097 的故障与错误索引：

| 症状/错误线索（R07-HW-07-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_scope_bw，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-097 的边界测试覆盖 64 GB、8-bit、50 MHz、25 MB/s、块 512 B 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-097）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R07-HW-07-097）

> 以下链接把 R07-HW-07-097 中的 eMMC 转 SD 适配器与测试 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust serde + postcard 配置存储：二进制格式与序列化落盘（清单）](/docs/software/r07-sw02-rust-storage/097-eeprom-13-02-binary-format-persist)（软件编程 · SW-02）
- [硬件路线第 3 站 SD 卡槽设计：验收标准与自测（清单）](/docs/course/r07-cr05-hardware-storage-roadmap/010-sdcard-03-15-storage-acceptance-check)（课程路线 · CR-05）
- [STM32WB 无线双核存储：实测基线与验收（冷启动）](/docs/chips/r07-ch01-stm32-storage/046-ota-11-20-measured-storage-baseline)（芯片专栏 · CH-01）
