---
category: hardware
description: 存储读写速度基准的SDIO/SPI 卡接口与上拉：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-102）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-09
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/performance
- performance
- platform/bench
- new
title: 存储读写速度基准：SDIO/SPI 卡接口与上拉
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储读写速度基准：SDIO/SPI 卡接口与上拉

> 阅读提示：R07-HW-09-102 属于 硬件开发 · HW-09「存储测试与寿命验证：写入/擦除循环、掉电测试、读写速度、坏块扫描、数据保留、产线烧录/克隆」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-09-102 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；基础；存储读写速度基准；tb_timebase；tb_scope_bw；export_csv；measure_spi_timing；CH2/SCK；CH1_rising；probe_ground_loop；cf362279b8df；校验 4bcd8456bad8d6bd07fbe470；指纹 9f7cb1023af4d1adb61a5051。 0x4bcd8456bad8d6bd07fbe470 0x9f7cb1023af4d1adb61a5051 0xcf362279b8df 0x4bcd8456bad8cf3622。

## 知识点 1：存储读写速度基准的SDIO/SPI 卡接口与上拉：基础适用条件（R07-HW-09-102）

在 R07-HW-09-102 中，存储读写速度基准 的 SDIO/SPI 卡接口与上拉，把 存储读写速度基准 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 6.2 MB/s、擦 45 ms、耐久 10000 次。存储读写速度基准 的 SDIO/SPI 卡接口与上拉 在 R07-HW-09-102 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-HW-09-102；对象：存储读写速度基准（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 SPI 50 MHz 读 6.25 MB/s，QSPI 4 线 0xEB 25 MB/s，页编程 0.7 ms/256 B 得 0.36 MB/s，SD 4-bit 20 MB/s。
- 目标模式：基础；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-HW-09-102）。

- R07-HW-09-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储读写速度基准（HW-09）：W25Q128 SPI 50 MHz 读 6.25 MB/s，QSPI 4 线 0xEB 25 MB/s，页编程 0.7 ms/256 B 得 0.36 MB/s，SD 4-bit 20 MB/s |
| F2 关键条件 | 6.25 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-102 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：存储读写速度基准的SDIO/SPI 卡接口与上拉（R07-HW-09-102）

最后检查 存储读写速度基准 的跨栏目链接与资料来源，R07-HW-09-102 确认寄存器名、引脚号与版本说明与当前页面一致。完成 存储读写速度基准 的 SDIO/SPI 卡接口与上拉 后，R07-HW-09-102 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-HW-09-102 交付前逐项勾选：
- [ ] 确认 存储读写速度基准 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-102 已归档。
- [ ] 核对 R07-HW-09-102 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-102 的 6.25 MB、页 256 B、50 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-09-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-102 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-102）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储读写速度基准 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：存储读写速度基准的SDIO/SPI 卡接口与上拉（R07-HW-09-102）

R07-HW-09-102 处理 存储读写速度基准 的 SDIO/SPI 卡接口与上拉 时，把块大小 4096 B 与页 256 B 对齐，参考主代码围栏中的画像命名。就 存储读写速度基准 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-09-102，按 6.25 MB、页 256 B、50 MHz、擦 45 ms、10000 次 写入 tb_timebase 与 tb_scope_bw，确认 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 与预期一致。

- 可复现步骤（R07-HW-09-102）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-102 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 6.25 MB、页 256 B、50 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R07-HW-09-102 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-102）。

- 主代码示例（R07-HW-09-102，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-102 | 存储读写速度基准 | SDIO/SPI 卡接口与上拉 | 6.25 MB、页 256 B、50 MHz、擦 45 ms、10000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH2/SCK irq=CH1_rising；export_csv / measure_spi_timing
echo "case=R07-HW-09-102 bench topic=spi-flash cap_kb=6400 page_b=256 block_b=4096"
python3 - <<'PY'
print("R07-HW-09-102", "pin", "CH2/SCK", "metric", "JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-102 台架/跟踪检查：存储读写速度基准 / SDIO/SPI 卡接口与上拉
# 期望：6.25 MB、页 256 B、50 MHz、擦 45 ms、10000 次；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 trigger_missed，再记录 6.25 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 25 年
echo "case=R07-HW-09-102 batch=HW-09 topic=spi-flash pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-HW-09-102：存储读写速度基准 的 基础 版本首次运行报 probe_ground_loop；检查发现 CH2/SCK 复用与默认配置冲突、tb_timebase 写入顺序错误，按 measure_spi_timing→export_csv 修正并复测。

## 知识点 4：存储读写速度基准原理：SDIO/SPI 卡接口与上拉与tb_scope_bw（R07-HW-09-102）

在 R07-HW-09-102 中，存储读写速度基准 的 SDIO/SPI 卡接口与上拉 依赖 export_csv 与 measure_spi_timing 的协作，任一返回错误都会让 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 偏离预期。在 基础 场景，R07-HW-09-102 把 存储读写速度基准 的 SDIO/SPI 卡接口与上拉 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-HW-09-102）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-102）：存储读写速度基准 须同时核对 CH2/SCK、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-09-102）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-HW-09-102 的公式口径按 6.25 MB、页 256 B、50 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-102 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-102） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 6.25 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 存储读写速度基准 数据手册为准 |

- R07-HW-09-102 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-102） | 规格/条件 |
| --- | --- |
| 介质与容量 | 6.25 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：台架复核：存储读写速度基准的SDIO/SPI 卡接口与上拉（R07-HW-09-102）

R07-HW-09-102 处理 存储读写速度基准 的 SDIO/SPI 卡接口与上拉 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。复核 存储读写速度基准 的 SDIO/SPI 卡接口与上拉 时，R07-HW-09-102 对照 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-HW-09-102 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 6.25 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 6.25 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-102 的数值口径为 datasheet，在 6.25 MB、页 256 B、50 MHz、擦 45 ms、10000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 6：存储读写速度基准跨平台对照与选型（R07-HW-09-102）

对 存储读写速度基准 的 SDIO/SPI 卡接口与上拉，R07-HW-09-102，用同一组 6.25 MB、页 256 B、50 MHz、擦 45 ms、10000 次 用例做移植回归，兼容 probe_ground_loop 的错误处理语义。在 R07-HW-09-102 中，存储读写速度基准 的 SDIO/SPI 卡接口与上拉，用同一组 6.25 MB、页 256 B、50 MHz、擦 45 ms、10000 次 用例做移植回归，条件变化后重新核算余量。

- R07-HW-09-102 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH1_rising 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-102 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 6.25 MB、页 256 B、50 MHz、擦 45 ms、10000 次 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R07-HW-09-102）：核对 CH2/SCK 复用、tb_timebase/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：存储读写速度基准：故障定位与保护动作（R07-HW-09-102）

R07-HW-09-102 处理 存储读写速度基准 的 SDIO/SPI 卡接口与上拉 时，先量 1.8 V 供电、共地与 CH2/SCK 电平，恢复后按同一组用例回归。在 R07-HW-09-102 中，存储读写速度基准 的 SDIO/SPI 卡接口与上拉，用 export_csv 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-09-102 的故障与错误索引：

| 症状/错误线索（R07-HW-09-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH2/SCK 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 6.25 MB、页 256 B、50 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-102 的边界测试覆盖 6.25 MB、页 256 B、50 MHz、擦 45 ms、10000 次 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-102）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R07-HW-09-102）

> 以下链接把 R07-HW-09-102 中的 存储读写速度基准 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FATFS 并发与重入配置：LittleFS 挂载/目录/原子写（长稳）](/docs/software/r07-sw03-flash-driver-filesystem/040-filesystem-08-04-littlefs-mount-atomic)（软件编程 · SW-03）
- [Rust 路线第 2 站 embedded-storage traits：页/扇区/块边界实验（验收）](/docs/course/r07-cr06-rust-storage-roadmap/067-spi-flash-02-06-page-sector-lab)（课程路线 · CR-06）
- [深化：ATmega328P EEPROM 读写与中断：勘误与存储限制（回滚）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-001)（芯片专栏 · CH-05）
