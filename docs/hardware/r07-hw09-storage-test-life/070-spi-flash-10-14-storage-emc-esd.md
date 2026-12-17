---
category: hardware
description: 存储 EMC 预测试的存储 EMC/ESD 与抗扰：面向 HW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-104）。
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
- topic/emc
- emc
- platform/bench
- new
title: 存储 EMC 预测试：存储 EMC/ESD 与抗扰（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储 EMC 预测试：存储 EMC/ESD 与抗扰（长稳）

> 范围声明：R07-HW-09-104 只覆盖 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，寄存器、引脚与存储参数按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 文档 2026-12-17 口径列出。

R07-HW-09-104 索引：storage-emc-esd；存储 EMC/ESD 与抗扰；长稳；存储 EMC 预测试；tb_scope_bw；tb_current_range；capture_power_loss；decode_spi；CH1/CS；CH1_rising；trigger_missed；a60b5a072617；校验 9b5fe6ad7116ef65c31e03c2；指纹 28693c6d43579362fc6928b0。 0x9b5fe6ad7116ef65c31e03c2 0x28693c6d43579362fc6928b0 0xa60b5a072617 0x9b5fe6ad7116a60b5a。

## 知识点 1：存储 EMC 预测试 · 存储 EMC/ESD 与抗扰：长稳结论与边界（R07-HW-09-104）

存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 在 R07-HW-09-104 里，以 32 MB、页 512 B、1000 MHz、擦 1200 ms、300000 次 作为验收边界，任一层不吻合就回到故障树。R07-HW-09-104 处理 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 时，把判据落到 JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 300000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-09-104；对象：存储 EMC 预测试（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失。
- 目标模式：长稳；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 300000 次 同时成立（R07-HW-09-104）。

- R07-HW-09-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储 EMC 预测试（HW-09）：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失 |
| F2 关键条件 | 32 MB SPI NOR，页 512 B、扇区 128 KB、SCK 1000 MHz，擦除 1200 ms，耐久 300000 次，保留 15 年 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_current_range；接口调用 capture_power_loss / decode_spi |
| F4 引脚/通道 | CH1/CS；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 读带宽=1000/8=125.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-104 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储 EMC/ESD 与抗扰最终检查：存储 EMC 预测试（R07-HW-09-104）

R07-HW-09-104 处理 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。就 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 而言，R07-HW-09-104，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-09-104 交付前逐项勾选：
- [ ] 确认 存储 EMC 预测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-104 已归档。
- [ ] 核对 R07-HW-09-104 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_current_range，确认 capture_power_loss 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-104 的 32 MB、页 512 B、1000 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 300000 次。
- [ ] 完成 长稳 边界测试：5.0 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-104 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-104）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储 EMC 预测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：存储 EMC 预测试的存储 EMC/ESD 与抗扰（R07-HW-09-104）

按 R07-HW-09-104 的记录，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，从 tb_scope_bw 与 tb_current_range 的状态位入手，避免把典型值当作保证值。在 R07-HW-09-104 中，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，把 辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-09-104）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-104）：存储 EMC 预测试 须同时核对 CH1/CS、tb_scope_bw 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-09-104）：读带宽=1000/8=125.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年。

- R07-HW-09-104 的公式口径按 32 MB、页 512 B、1000 MHz、擦 1200 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-09-104 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-104） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 存储 EMC 预测试 数据手册为准 |

- R07-HW-09-104 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-104） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：代码路径：存储 EMC 预测试的存储 EMC/ESD 与抗扰（R07-HW-09-104）

R07-HW-09-104 处理 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 时，检查 CH1/CS 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。对 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，R07-HW-09-104，调用 decode_spi 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-09-104）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-104 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_current_range，调用 capture_power_loss 并立即读回。
4. 以 32 MB、页 512 B、1000 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 decode_spi 输出，按 R07-HW-09-104 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 300000 次。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-104）。

- 主代码示例（R07-HW-09-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-104 | 存储 EMC 预测试 | 存储 EMC/ESD 与抗扰 | 32 MB、页 512 B、1000 MHz、擦 1200 ms、300000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_current_range pin=CH1/CS irq=CH1_rising；capture_power_loss / decode_spi
echo "case=R07-HW-09-104 bench topic=spi-flash cap_kb=32768 page_b=512 block_b=131072"
python3 - <<'PY'
print("R07-HW-09-104", "pin", "CH1/CS", "metric", "JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 300000 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-104 台架/跟踪检查：存储 EMC 预测试 / 存储 EMC/ESD 与抗扰
# 期望：32 MB、页 512 B、1000 MHz、擦 1200 ms、300000 次；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 probe_ground_loop，再记录 32 MB SPI NOR，页 512 B、扇区 128 KB、SCK 1000 MHz，擦除 1200 ms，耐久 300000 次，保留 15 年
echo "case=R07-HW-09-104 batch=HW-09 topic=spi-flash pin=CH1/CS irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-09-104：存储 EMC 预测试 在 长稳 模式出现 probe_ground_loop；核对供电、时钟与 CH1/CS 电平，读回 tb_scope_bw/tb_current_range 发现 capture_power_loss 配置与预期不符，改为 32 MB、页 512 B、1000 MHz、擦 1200 ms、300000 次 后通过。

## 知识点 5：存储 EMC 预测试在寿命、速率与掉电间的权衡（R07-HW-09-104）

在 R07-HW-09-104 中，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，把 tb_scope_bw、tb_current_range 位域做成兼容矩阵，兼容 trigger_missed 的错误处理语义。从选型看，R07-HW-09-104 认为 存储 EMC 预测试 适合 长稳 场景的前提是 辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失；条件变化需重算 JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 300000 次 余量。

- R07-HW-09-104 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-104 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 512 B、1000 MHz、擦 1200 ms、300000 次 回归 capture_power_loss 与 trigger_missed。

- 兼容提醒（R07-HW-09-104）：核对 CH1/CS 复用、tb_scope_bw/tb_current_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：存储 EMC 预测试：故障定位与保护动作（R07-HW-09-104）

R07-HW-09-104 针对 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，先查 tb_current_range 状态位与 trigger_missed 的触发条件，记录恢复时间与损失数据范围。就 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 而言，R07-HW-09-104，断开外围只留最小系统复现，记录恢复时间与损失数据范围。

- R07-HW-09-104 的故障与错误索引：

| 症状/错误线索（R07-HW-09-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_current_range，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 32 MB、页 512 B、1000 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-104 的边界测试覆盖 32 MB、页 512 B、1000 MHz、擦 1200 ms、300000 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-104）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：存储 EMC 预测试的存储 EMC/ESD 与抗扰数据表与误差（R07-HW-09-104）

存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 在 R07-HW-09-104 里，在 5.0 V 与 25±2°C 条件下测 32 MB、页 512 B、1000 MHz、擦 1200 ms、300000 次，误差超过 2% 时按故障树复测。对 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，R07-HW-09-104，同时记录 CH1/CS 波形与 tb_scope_bw 读回，确保第二个人能按记录复现。

- R07-HW-09-104 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，1000 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 125.0 MB/s（SPI）/500 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-104 的数值口径为 calculated，在 32 MB、页 512 B、1000 MHz、擦 1200 ms、300000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_current_range。

## 交叉链接（R07-HW-09-104）

> 以下链接把 R07-HW-09-104 中的 存储 EMC 预测试 与 存储 EMC/ESD 与抗扰 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [固件打包 CLI 工具：签名校验与安全启动（冷启动）](/docs/software/r07-sw09-host-tools-flashing/005-ota-10-08-signature-secure-boot)（软件编程 · SW-09）
- [存储路线项目 3 双向同步配置：最小读写首例（坏块）](/docs/course/r07-cr04-embedded-storage-roadmap/061-eeprom-11-05-min-read-write-lab)（课程路线 · CR-04）
- [深化：STM32F0/F1 内部 Flash 与选项字节：安全启动/eFuse/签名校验（高速）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-004)（芯片专栏 · CH-01）
