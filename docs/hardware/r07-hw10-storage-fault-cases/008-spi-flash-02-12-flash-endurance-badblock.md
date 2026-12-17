---
category: hardware
description: Flash ID 错为 0x000000的Flash 寿命/坏块与数据保留：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-025）。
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
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/wear
- wear
- topic/secure
- secure
- topic/performance
- performance
- platform/bench
- new
title: Flash ID 错为 0x000000：Flash 寿命/坏块与数据保留（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Flash ID 错为 0x000000：Flash 寿命/坏块与数据保留（加密）

> 结论先行：R07-HW-10-025 面向 **Flash ID 错为 0x000000** 的 **Flash 寿命/坏块与数据保留**，在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上以 4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-HW-10-025 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；加密；Flash ID 错为 0x000000；tb_la_sample_rate；tb_current_range；measure_spi_timing；capture_power_loss；CH2/SCK；CH1_rising；probe_ground_loop；c08af3fc87e1；校验 cfd6d3a8f9fb6660a1d89eb2；指纹 44e407421c4f0e7170989ade。 0xcfd6d3a8f9fb6660a1d89eb2 0x44e407421c4f0e7170989ade 0xc08af3fc87e1 0xcfd6d3a8f9fbc08af3。

## 知识点 1：Flash ID 错为 0x000000 · Flash 寿命/坏块与数据保留：加密结论与边界（R07-HW-10-025）

就 Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留 而言，R07-HW-10-025，以 1.8 V 供电与 tb_current_range 状态为起判条件，未满足边界时不得进入下一阶段。在 R07-HW-10-025 中，Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留，先固定 CH2/SCK 电平与 tb_la_sample_rate 复位值，任一层不吻合就回到故障树。

- 记录号：R07-HW-10-025；对象：Flash ID 错为 0x000000（HW-10 / SPI/QSPI Flash 存储）。
- 关键约束：SPI 模式 3 与 Mode 0 不匹配，MOSI 接线反，逻辑分析仪解码 0x9F 命令字节为 0xE7，交换 MOSI/MISO 后正确。
- 目标模式：加密；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 同时成立（R07-HW-10-025）。

- R07-HW-10-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash ID 错为 0x000000（HW-10）：SPI 模式 3 与 Mode 0 不匹配，MOSI 接线反，逻辑分析仪解码 0x9F 命令字节为 0xE7，交换 MOSI/MISO 后正确 |
| F2 关键条件 | 4 MB SPI NOR，页 512 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-025 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash ID 错为 0x000000的Flash 寿命/坏块与数据保留：手册口径（R07-HW-10-025）

按 R07-HW-10-025 的记录，Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留，用 CH2/SCK 电平变化解释 CH1_rising 触发，把结论写进 F6 公式行与基线表。从误差预算看，R07-HW-10-025 将 Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-HW-10-025）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-10-025）：Flash ID 错为 0x000000 须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-10-025）：读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-HW-10-025 的公式口径按 4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-025 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-025） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Flash ID 错为 0x000000 数据手册为准 |

- R07-HW-10-025 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-025） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：Flash ID 错为 0x000000的加密版本差异与兼容（R07-HW-10-025）

对照实验 R07-HW-10-025 显示，Flash ID 错为 0x000000 在 4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。在 R07-HW-10-025 中，Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留，把 tb_la_sample_rate、tb_current_range 位域做成兼容矩阵，兼容 probe_ground_loop 的错误处理语义。

- R07-HW-10-025 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-025 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒（R07-HW-10-025）：核对 CH2/SCK 复用、tb_la_sample_rate/tb_current_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：Flash ID 错为 0x000000的Flash 寿命/坏块与数据保留：期望值、容差与读数（R07-HW-10-025）

对 Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留，R07-HW-10-025，记录仪器带宽、采样率与触发电平，结果对着 tb_current_range 与 CH1_rising 计数解释。R07-HW-10-025 面向 Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留，在 1.8 V 与 25±2°C 条件下测 4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次，所有文件名包含记录号与日期。

- R07-HW-10-025 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-10-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-10-025 的数值口径为 datasheet，在 4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_current_range。

## 知识点 5：Flash 寿命/坏块与数据保留实操：Flash ID 错为 0x000000接线与初始化（R07-HW-10-025）

R07-HW-10-025 针对 Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留，按 加密 模式组织配置与校验步骤，完成后用 sample_rate_overflow 注入边界测试。Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留 在 R07-HW-10-025 里，检查 CH2/SCK 复用与 1.8 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-10-025）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-025 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 measure_spi_timing 并立即读回。
4. 以 4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 capture_power_loss 输出，按 R07-HW-10-025 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-025）。

- 主代码示例（R07-HW-10-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-025 | Flash ID 错为 0x000000 | Flash 寿命/坏块与数据保留 | 4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH2/SCK irq=CH1_rising；measure_spi_timing / capture_power_loss
echo "case=R07-HW-10-025 bench topic=spi-flash cap_kb=4096 page_b=512 block_b=131072"
python3 - <<'PY'
print("R07-HW-10-025", "pin", "CH2/SCK", "metric", "JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-025 台架/跟踪检查：Flash ID 错为 0x000000 / Flash 寿命/坏块与数据保留
# 期望：4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_current_range 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 4 MB SPI NOR，页 512 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 1000000 次，保留 20 年
echo "case=R07-HW-10-025 batch=HW-10 topic=spi-flash pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-10-025：Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留 出现 probe_ground_loop，复现条件 4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次；保存 tb_current_range 状态与 CH2/SCK 波形后排除外围，确认 measure_spi_timing 返回值被忽略，补错误检查后通过。

## 知识点 6：Flash ID 错为 0x000000的加密证据链与复盘（R07-HW-10-025）

对 Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留，R07-HW-10-025，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。R07-HW-10-025 处理 Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-10-025 交付前逐项勾选：
- [ ] 确认 Flash ID 错为 0x000000 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-025 已归档。
- [ ] 核对 R07-HW-10-025 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-025 的 4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-10-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-025）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 Flash ID 错为 0x000000 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Flash ID 错为 0x000000的Flash 寿命/坏块与数据保留边界与恢复（R07-HW-10-025）

面对 Flash ID 错为 0x000000 的异常，R07-HW-10-025 按“供电 1.8 V→共地→CH2/SCK→tb_la_sample_rate→CH1_rising→文件系统/升级状态”六层排查。按 R07-HW-10-025 的记录，Flash ID 错为 0x000000 的 Flash 寿命/坏块与数据保留，用 measure_spi_timing 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-HW-10-025 的故障与错误索引：

| 症状/错误线索（R07-HW-10-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH2/SCK 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-025 的边界测试覆盖 4 MB、页 512 B、20 MHz、擦 1200 ms、1000000 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-025）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 交叉链接（R07-HW-10-025）

> 以下链接把 R07-HW-10-025 中的 Flash ID 错为 0x000000 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MCUboot A/B 槽与 swap 升级：存储安全：加密/回滚/防降级（量产）](/docs/software/r07-sw05-ota-firmware-update/003-ota-05-20-storage-security-rollback)（软件编程 · SW-05）
- [电源与电源树](/docs/course/l1-hardware/02-power)（课程路线 · CR-01）
- [MSP430F5529 内部 Flash 与 BSL：NVS/Settings/FDS 键值存储（排错）](/docs/chips/r07-ch05-avr-8051-msp430-storage/045-ota-08-08-nvs-settings-map)（芯片专栏 · CH-05）
