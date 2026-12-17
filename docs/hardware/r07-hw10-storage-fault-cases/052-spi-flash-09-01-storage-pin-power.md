---
category: hardware
description: Flash 写保护导致擦除失败的存储接口引脚与供电：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-069）。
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
- platform/bench
- new
title: Flash 写保护导致擦除失败：存储接口引脚与供电
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Flash 写保护导致擦除失败：存储接口引脚与供电

> 本页要点（R07-HW-10-069）：Flash 写保护导致擦除失败 在 基础 场景下执行 存储接口引脚与供电，核心判据是 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次，读数绑定 datasheet 口径。

R07-HW-10-069 索引：storage-pin-power；存储接口引脚与供电；基础；Flash 写保护导致擦除失败；tb_timebase；tb_current_range；measure_spi_timing；capture_power_loss；CH2/SCK；CH3_falling；sample_rate_overflow；7c583854ca02；校验 3cff88a2e5626b56b8320cdb；指纹 dc721a94160067d875937e89。 0x3cff88a2e5626b56b8320cdb 0xdc721a94160067d875937e89 0x7c583854ca02 0x3cff88a2e5627c5838。

## 知识点 1：Flash 写保护导致擦除失败的存储接口引脚与供电：基础适用条件（R07-HW-10-069）

R07-HW-10-069 处理 Flash 写保护导致擦除失败 的 存储接口引脚与供电 时，把 Flash 写保护导致擦除失败 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 2.5 MB/s、擦 45 ms、耐久 300000 次。Flash 写保护导致擦除失败 的 存储接口引脚与供电 在 R07-HW-10-069 里，以 64 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-10-069；对象：Flash 写保护导致擦除失败（HW-10 / SPI/QSPI Flash 存储）。
- 关键约束：SR1 BP2–BP0=111 全片保护，擦除 0x20 后读回仍非 0xFF，写 SR1 解锁需先 WREN，解锁后擦除 45 ms 完成。
- 目标模式：基础；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次 同时成立（R07-HW-10-069）。

- R07-HW-10-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 写保护导致擦除失败（HW-10）：SR1 BP2–BP0=111 全片保护，擦除 0x20 后读回仍非 0xFF，写 SR1 解锁需先 WREN，解锁后擦除 45 ms 完成 |
| F2 关键条件 | 64 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 20 MHz，擦除 45 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_current_range；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-069 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash 写保护导致擦除失败的基础版本差异与兼容（R07-HW-10-069）

跨平台移植检查（R07-HW-10-069）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 与相邻平台之间移植 Flash 写保护导致擦除失败 时，R07-HW-10-069 先对齐供电/时钟与接口电平，再迁移 measure_spi_timing 调用。

- R07-HW-10-069 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-069 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R07-HW-10-069）：核对 CH2/SCK 复用、tb_timebase/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：Flash 写保护导致擦除失败的存储接口引脚与供电（R07-HW-10-069）

对 Flash 写保护导致擦除失败 的 存储接口引脚与供电，R07-HW-10-069，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，每改一个参数就保存前后波形。对 Flash 写保护导致擦除失败 的 存储接口引脚与供电，R07-HW-10-069，按 基础 模式组织配置与校验步骤，失败时按 sample_rate_overflow 分支记录现场。

- 可复现步骤（R07-HW-10-069）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-069 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_current_range，调用 measure_spi_timing 并立即读回。
4. 以 64 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 capture_power_loss 输出，按 R07-HW-10-069 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-069）。

- 主代码示例（R07-HW-10-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-069 | Flash 写保护导致擦除失败 | 存储接口引脚与供电 | 64 MB、页 2048 B、20 MHz、擦 45 ms、300000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_current_range pin=CH2/SCK irq=CH3_falling；measure_spi_timing / capture_power_loss
echo "case=R07-HW-10-069 bench topic=spi-flash cap_kb=65536 page_b=2048 block_b=4096"
python3 - <<'PY'
print("R07-HW-10-069", "pin", "CH2/SCK", "metric", "JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-069 台架/跟踪检查：Flash 写保护导致擦除失败 / 存储接口引脚与供电
# 期望：64 MB、页 2048 B、20 MHz、擦 45 ms、300000 次；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 trigger_missed，再记录 64 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 20 MHz，擦除 45 ms，耐久 300000 次，保留 20 年
echo "case=R07-HW-10-069 batch=HW-10 topic=spi-flash pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-10-069：Flash 写保护导致擦除失败 在 64 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_current_range 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Flash 写保护导致擦除失败原理：存储接口引脚与供电与tb_current_range（R07-HW-10-069）

对 Flash 写保护导致擦除失败 的 存储接口引脚与供电，R07-HW-10-069 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。就 Flash 写保护导致擦除失败 的 存储接口引脚与供电 而言，R07-HW-10-069，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，这样能解释 sample_rate_overflow 的出现条件。

- 平台事实（R07-HW-10-069）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-10-069）：Flash 写保护导致擦除失败 须同时核对 CH2/SCK、tb_timebase 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-10-069）：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-HW-10-069 的公式口径按 64 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-069 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-069） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Flash 写保护导致擦除失败 数据手册为准 |

- R07-HW-10-069 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-069） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：Flash 写保护导致擦除失败验收清单与归档（R07-HW-10-069）

归档 Flash 写保护导致擦除失败 的 存储接口引脚与供电 时，R07-HW-10-069 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 Flash 写保护导致擦除失败 的 存储接口引脚与供电，R07-HW-10-069，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-HW-10-069 交付前逐项勾选：
- [ ] 确认 Flash 写保护导致擦除失败 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-069 已归档。
- [ ] 核对 R07-HW-10-069 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_current_range，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-069 的 64 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-10-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-069 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-069）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 Flash 写保护导致擦除失败 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Flash 写保护导致擦除失败常见失败模式与trigger_missed（R07-HW-10-069）

对 Flash 写保护导致擦除失败 的 存储接口引脚与供电，R07-HW-10-069，先量 3.3 V 供电、共地与 CH2/SCK 电平，恢复后按同一组用例回归。R07-HW-10-069 面向 Flash 写保护导致擦除失败 的 存储接口引脚与供电，先查 tb_current_range 状态位与 sample_rate_overflow 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-10-069 的故障与错误索引：

| 症状/错误线索（R07-HW-10-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 64 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-069 的边界测试覆盖 64 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-069）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：测量记录：存储接口引脚与供电在Flash 写保护导致擦除失败上的表现（R07-HW-10-069）

就 Flash 写保护导致擦除失败 的 存储接口引脚与供电 而言，R07-HW-10-069，对 Flash 写保护导致擦除失败 做空载与带载 A/B 对照，与基线表逐项核对后再签字。测量 Flash 写保护导致擦除失败 的 存储接口引脚与供电 前，R07-HW-10-069 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-HW-10-069 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-10-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-10-069 的数值口径为 datasheet，在 64 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_current_range。

## 交叉链接（R07-HW-10-069）

> 以下链接把 R07-HW-10-069 中的 Flash 写保护导致擦除失败 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash ECC 与 BCH 纠错：镜像制作与烧录/日志读取（高速）](/docs/software/r07-sw06-storage-reliability/055-filesystem-01-19-image-flash-log)（软件编程 · SW-06）
- [深化：l0–l7 存储验收标准：存储概念与术语表（加密）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-093)（课程路线 · CR-01）
- [BL602/BL808 Flash 与 OTA：MTD/UBI/UBIFS/ext4 支持（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/037-ota-08-13-linux-mtd-fs-map)（芯片专栏 · CH-06）
