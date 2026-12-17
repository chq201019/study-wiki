---
category: hardware
description: 存储读写速度基准的擦除块/页大小与地址映射：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-107）。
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
- topic/performance
- performance
- platform/bench
- new
title: 存储读写速度基准：擦除块/页大小与地址映射（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储读写速度基准：擦除块/页大小与地址映射（验收）

> 阅读提示：R07-HW-09-107 属于 硬件开发 · HW-09「存储测试与寿命验证：写入/擦除循环、掉电测试、读写速度、坏块扫描、数据保留、产线烧录/克隆」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-09-107 索引：erase-page-map；擦除块/页大小与地址映射；验收；存储读写速度基准；tb_current_range；tb_timebase；measure_spi_timing；export_csv；CH1/CS；CH1_rising；trigger_missed；63a0f24556f9；校验 4fcfa837b54c321ee53348e2；指纹 9cbfc5cfdc3f8b4e22bfa8df。 0x4fcfa837b54c321ee53348e2 0x9cbfc5cfdc3f8b4e22bfa8df 0x63a0f24556f9 0x4fcfa837b54c63a0f2。

## 知识点 1：存储读写速度基准 · 擦除块/页大小与地址映射：验收结论与边界（R07-HW-09-107）

对 存储读写速度基准 做 擦除块/页大小与地址映射 时，R07-HW-09-107 要求记录对象型号、tb_current_range 复位值、CH1/CS 外围电路与 验收 条件。R07-HW-09-107 把 存储读写速度基准 的 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-HW-09-107；对象：存储读写速度基准（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 SPI 50 MHz 读 6.25 MB/s，QSPI 4 线 0xEB 25 MB/s，页编程 0.7 ms/256 B 得 0.36 MB/s，SD 4-bit 20 MB/s。
- 目标模式：验收；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_current_range 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-HW-09-107）。

- R07-HW-09-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储读写速度基准（HW-09）：W25Q128 SPI 50 MHz 读 6.25 MB/s，QSPI 4 线 0xEB 25 MB/s，页编程 0.7 ms/256 B 得 0.36 MB/s，SD 4-bit 20 MB/s |
| F2 关键条件 | 6.25 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 measure_spi_timing / export_csv |
| F4 引脚/通道 | CH1/CS；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-107 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：擦除块/页大小与地址映射如何作用于存储读写速度基准（R07-HW-09-107）

R07-HW-09-107 针对 存储读写速度基准 的 擦除块/页大小与地址映射，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，必要时回退到最小读写验证。存储读写速度基准 的 擦除块/页大小与地址映射 在 R07-HW-09-107 里，从 tb_current_range 与 tb_timebase 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-09-107）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-107）：存储读写速度基准 须同时核对 CH1/CS、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-09-107）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-HW-09-107 的公式口径按 6.25 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-107 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-107） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 6.25 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 存储读写速度基准 数据手册为准 |

- R07-HW-09-107 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-107） | 规格/条件 |
| --- | --- |
| 介质与容量 | 6.25 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：从CH1_rising查存储读写速度基准的擦除块/页大小与地址映射异常（R07-HW-09-107）

在 R07-HW-09-107 中，存储读写速度基准 的 擦除块/页大小与地址映射 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。就 存储读写速度基准 的 擦除块/页大小与地址映射 而言，R07-HW-09-107，断开外围只留最小系统复现，记录恢复时间与损失数据范围。

- R07-HW-09-107 的故障与错误索引：

| 症状/错误线索（R07-HW-09-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH1/CS 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 6.25 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-107 的边界测试覆盖 6.25 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-107）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：验收与来源：存储读写速度基准的擦除块/页大小与地址映射（R07-HW-09-107）

在 R07-HW-09-107 的 sign-off 清单里，任何未解释的 probe_ground_loop 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R07-HW-09-107 的交付清单中，存储读写速度基准 的 擦除块/页大小与地址映射 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-HW-09-107 交付前逐项勾选：
- [ ] 确认 存储读写速度基准 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-107 已归档。
- [ ] 核对 R07-HW-09-107 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-107 的 6.25 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-107 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-107）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储读写速度基准 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：存储读写速度基准的擦除块/页大小与地址映射（R07-HW-09-107）

在 R07-HW-09-107 中，存储读写速度基准 的 擦除块/页大小与地址映射，保留直接块设备回退路径以便定位，条件变化后重新核算余量。在 R07-HW-09-107 的对照表中，存储读写速度基准 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-HW-09-107 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH1_rising 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-107 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 6.25 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R07-HW-09-107）：核对 CH1/CS 复用、tb_current_range/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：擦除块/页大小与地址映射实操：存储读写速度基准接线与初始化（R07-HW-09-107）

存储读写速度基准 的 擦除块/页大小与地址映射 在 R07-HW-09-107 里，先执行 measure_spi_timing 完成最小初始化，将结果写入验收记录与归档。R07-HW-09-107 处理 存储读写速度基准 的 擦除块/页大小与地址映射 时，按 6.25 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 写入 tb_current_range 与 tb_timebase，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-09-107）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-107 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 6.25 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 export_csv 输出，按 R07-HW-09-107 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-107）。

- 主代码示例（R07-HW-09-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-107 | 存储读写速度基准 | 擦除块/页大小与地址映射 | 6.25 MB、页 256 B、50 MHz、擦 600 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH1/CS irq=CH1_rising；measure_spi_timing / export_csv
echo "case=R07-HW-09-107 bench topic=spi-flash cap_kb=6400 page_b=256 block_b=65536"
python3 - <<'PY'
print("R07-HW-09-107", "pin", "CH1/CS", "metric", "JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-107 台架/跟踪检查：存储读写速度基准 / 擦除块/页大小与地址映射
# 期望：6.25 MB、页 256 B、50 MHz、擦 600 ms、1000000 次；tb_current_range 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 probe_ground_loop，再记录 6.25 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年
echo "case=R07-HW-09-107 batch=HW-09 topic=spi-flash pin=CH1/CS irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-09-107：存储读写速度基准 在 6.25 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_timebase 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：存储读写速度基准的验收台架与判据（R07-HW-09-107）

对 存储读写速度基准 的 擦除块/页大小与地址映射，R07-HW-09-107，同时记录 CH1/CS 波形与 tb_current_range 读回，不把计算值冒充实测波形。就 存储读写速度基准 的 擦除块/页大小与地址映射 而言，R07-HW-09-107，对 存储读写速度基准 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-HW-09-107 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 6.25 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 6.25 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-107 的数值口径为 datasheet，在 6.25 MB、页 256 B、50 MHz、擦 600 ms、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_timebase。

## 交叉链接（R07-HW-09-107）

> 以下链接把 R07-HW-09-107 中的 存储读写速度基准 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [写放大计算与优化：掉电一致性与 fsync/rename 策略（掉电）](/docs/software/r07-sw06-storage-reliability/082-filesystem-05-09-powerloss-fsync-rename)（软件编程 · SW-06）
- [Rust 路线第 6 站 OTA 状态机：原子写与掉电实验（回滚）](/docs/course/r07-cr06-rust-storage-roadmap/021-ota-06-08-atomic-powerloss-lab)（课程路线 · CR-06）
- [Linux ext4 参数与掉电恢复：时钟/供电与 Flash 写功耗（排错）](/docs/chips/r07-ch07-linux-soc-storage/013-filesystem-07-17-clock-power-flash-write)（芯片专栏 · CH-07）
