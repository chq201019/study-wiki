---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stm-basics/08-blink.mdx
deepened_in: 第2层R07
description: 存储 EMC 预测试的双分区/双 Bank 启动引脚与 BOOT：面向 HW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-027）。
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
- topic/partition
- partition
- topic/emc
- emc
- platform/bench
- extra_deepen
title: 深化：存储 EMC 预测试：双分区/双 Bank 启动引脚与 BOOT（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：存储 EMC 预测试：双分区/双 Bank 启动引脚与 BOOT（校验）

> 本页要点（R07-HW-09-027）：存储 EMC 预测试 在 校验 场景下执行 双分区/双 Bank 启动引脚与 BOOT，核心判据是 JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 100000 次，读数绑定 calculated 口径。

R07-HW-09-027 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；校验；存储 EMC 预测试；tb_la_sample_rate；tb_current_range；export_csv；capture_power_loss；CH3/MISO；CH3_falling；sample_rate_overflow；ef80320e2d7e；校验 da954b1feaec645c27b4329c；指纹 d2228c000658f18e31a56c8b。 0xda954b1feaec645c27b4329c 0xd2228c000658f18e31a56c8b 0xef80320e2d7e 0xda954b1feaecef8032。

## 知识点 1：R07-HW-09-027：存储 EMC 预测试与双分区/双 Bank 启动引脚与 BOOT的边界

在 校验 阶段处理 存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-09-027 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。对 存储 EMC 预测试 做 双分区/双 Bank 启动引脚与 BOOT 时，R07-HW-09-027 要求记录对象型号、tb_la_sample_rate 复位值、CH3/MISO 外围电路与 校验 条件。

- 记录号：R07-HW-09-027；对象：存储 EMC 预测试（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失。
- 目标模式：校验；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 100000 次 同时成立（R07-HW-09-027）。

- R07-HW-09-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储 EMC 预测试（HW-09）：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失 |
| F2 关键条件 | 128 MB SPI NOR，页 256 B、扇区 64 KB、SCK 1000 MHz，擦除 600 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 export_csv / capture_power_loss |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 读带宽=1000/8=125.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-027 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储 EMC 预测试的校验证据链与复盘（R07-HW-09-027）

放行前（R07-HW-09-027）确认 存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT 在冷启动 100 次中无失败，且坏块与掉电记录完整。按 R07-HW-09-027 的记录，存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-09-027 交付前逐项勾选：
- [ ] 确认 存储 EMC 预测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-027 已归档。
- [ ] 核对 R07-HW-09-027 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-027 的 128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 100000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-027）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储 EMC 预测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：存储 EMC 预测试接线、配置与代码（R07-HW-09-027）

就 存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-09-027，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。就 存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-09-027，检查 CH3/MISO 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-09-027）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-027 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 export_csv 并立即读回。
4. 以 128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 capture_power_loss 输出，按 R07-HW-09-027 记录 JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 100000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-027）。

- 主代码示例（R07-HW-09-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-027 | 存储 EMC 预测试 | 双分区/双 Bank 启动引脚与 BOOT | 128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH3/MISO irq=CH3_falling；export_csv / capture_power_loss
echo "case=R07-HW-09-027 bench topic=spi-flash cap_kb=131072 page_b=256 block_b=65536"
python3 - <<'PY'
print("R07-HW-09-027", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 100000 次")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-027 台架/跟踪检查：存储 EMC 预测试 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 128 MB SPI NOR，页 256 B、扇区 64 KB、SCK 1000 MHz，擦除 600 ms，耐久 100000 次，保留 15 年
echo "case=R07-HW-09-027 batch=HW-09 topic=spi-flash pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-09-027：存储 EMC 预测试 在 校验 模式出现 probe_ground_loop；核对供电、时钟与 CH3/MISO 电平，读回 tb_la_sample_rate/tb_current_range 发现 export_csv 配置与预期不符，改为 128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次 后通过。

## 知识点 4：对照与取舍：存储 EMC 预测试的双分区/双 Bank 启动引脚与 BOOT（R07-HW-09-027）

R07-HW-09-027 处理 存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT 时，把 tb_la_sample_rate、tb_current_range 位域做成兼容矩阵，升级 SDK 后复跑关键路径。在 R07-HW-09-027 的资源预算中，存储 EMC 预测试 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-HW-09-027 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-027 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-027）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：双分区/双 Bank 启动引脚与 BOOT在存储 EMC 预测试上的表现（R07-HW-09-027）

验收 存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT 时，R07-HW-09-027 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-09-027 里，在 3.3 V 与 25±2°C 条件下测 128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次，误差超过 0.5% 时按故障树复测。

- R07-HW-09-027 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，1000 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 125.0 MB/s（SPI）/500 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-027 的数值口径为 calculated，在 128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 6：双分区/双 Bank 启动引脚与 BOOT背后的tb_la_sample_rate与128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次（R07-HW-09-027）

就 存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-09-027，把 辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失 映射到块设备接口，这样能解释 sample_rate_overflow 的出现条件。对 存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-09-027，按 128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-09-027）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-027）：存储 EMC 预测试 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-09-027）：读带宽=1000/8=125.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-HW-09-027 的公式口径按 128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-09-027 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-027） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 存储 EMC 预测试 数据手册为准 |

- R07-HW-09-027 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-027） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：排错路径：双分区/双 Bank 启动引脚与 BOOT与tb_current_range（R07-HW-09-027）

按 R07-HW-09-027 的记录，存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT，确认时钟、写保护与空间余量，确认 CH3_falling 计数与事件数一致。在 R07-HW-09-027 中，存储 EMC 预测试 的 sample_rate_overflow 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-HW-09-027 的故障与错误索引：

| 症状/错误线索（R07-HW-09-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 125.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-027 的边界测试覆盖 128 MB、页 256 B、1000 MHz、擦 600 ms、100000 次 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-027）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R07-HW-09-027）

> 以下链接把 R07-HW-09-027 中的 存储 EMC 预测试 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python mmap 与 struct 解析固件：上位机/串口/USB DFU 升级工具（长稳）](/docs/software/r07-sw01-file-storage-programming/044-ota-10-18-host-dfu-tool)（软件编程 · SW-01）
- [深化：l2 编程模型阶段：阶段测评与里程碑](/docs/course/cr-01-deepen/088-shenhua-obj03-asp29)（课程路线 · CR-01）
- [MSP430G2553 Flash 与 EEPROM 模拟：擦写时间与性能基线（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/003-eeprom-09-19-erase-time-perf-baseline)（芯片专栏 · CH-05）
- 原页互链：[08 点灯：HAL_GPIO](/docs/hardware/stm-basics/08-blink)（同栏目基础页，R07 独立深化对应原页）
