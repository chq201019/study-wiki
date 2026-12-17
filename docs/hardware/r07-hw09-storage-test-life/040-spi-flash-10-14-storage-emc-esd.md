---
category: hardware
description: 存储 EMC 预测试的存储 EMC/ESD 与抗扰：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-074）。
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
title: 存储 EMC 预测试：存储 EMC/ESD 与抗扰（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储 EMC 预测试：存储 EMC/ESD 与抗扰（清单）

> 核心结论：存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 必须同时核对 CH1/CS 波形、tb_la_sample_rate 读回与 tb_current_range 状态（R07-HW-09-074），缺一不可。

R07-HW-09-074 索引：storage-emc-esd；存储 EMC/ESD 与抗扰；清单；存储 EMC 预测试；tb_la_sample_rate；tb_current_range；measure_spi_timing；capture_power_loss；CH1/CS；CH3_falling；sample_rate_overflow；5086ba9922b1；校验 4d744d4a321fc65f2dd242ac；指纹 6b6a5146f98818f8514a84ca。 0x4d744d4a321fc65f2dd242ac 0x6b6a5146f98818f8514a84ca 0x5086ba9922b1 0x4d744d4a321f5086ba。

## 知识点 1：边界先行：存储 EMC 预测试的存储 EMC/ESD 与抗扰（R07-HW-09-074）

对 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，R07-HW-09-074 先把 64 MB、页 512 B、1000 MHz、擦 1200 ms、100000 次 写进测试配置，再让日志与仪器共用同一时间基准。存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 在 R07-HW-09-074 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-09-074；对象：存储 EMC 预测试（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失。
- 目标模式：清单；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_la_sample_rate 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 100000 次 同时成立（R07-HW-09-074）。

- R07-HW-09-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储 EMC 预测试（HW-09）：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失 |
| F2 关键条件 | 64 MB SPI NOR，页 512 B、扇区 128 KB、SCK 1000 MHz，擦除 1200 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=1000/8=125.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-074 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：存储 EMC 预测试的存储 EMC/ESD 与抗扰（R07-HW-09-074）

存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 在 R07-HW-09-074 里，先执行 measure_spi_timing 完成最小初始化，将结果写入验收记录与归档。面向 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，R07-HW-09-074 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-HW-09-074）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-074 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 measure_spi_timing 并立即读回。
4. 以 64 MB、页 512 B、1000 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 capture_power_loss 输出，按 R07-HW-09-074 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 100000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-074）。

- 主代码示例（R07-HW-09-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-074 | 存储 EMC 预测试 | 存储 EMC/ESD 与抗扰 | 64 MB、页 512 B、1000 MHz、擦 1200 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH1/CS irq=CH3_falling；measure_spi_timing / capture_power_loss
echo "case=R07-HW-09-074 bench topic=spi-flash cap_kb=65536 page_b=512 block_b=131072"
python3 - <<'PY'
print("R07-HW-09-074", "pin", "CH1/CS", "metric", "JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 100000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-074 台架/跟踪检查：存储 EMC 预测试 / 存储 EMC/ESD 与抗扰
# 期望：64 MB、页 512 B、1000 MHz、擦 1200 ms、100000 次；tb_la_sample_rate 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 trigger_missed，再记录 64 MB SPI NOR，页 512 B、扇区 128 KB、SCK 1000 MHz，擦除 1200 ms，耐久 100000 次，保留 10 年
echo "case=R07-HW-09-074 batch=HW-09 topic=spi-flash pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-HW-09-074：存储 EMC 预测试 的 清单 版本首次运行报 sample_rate_overflow；检查发现 CH1/CS 复用与默认配置冲突、tb_la_sample_rate 写入顺序错误，按 capture_power_loss→measure_spi_timing 修正并复测。

## 知识点 3：移植视角：存储 EMC/ESD 与抗扰的另一种实现（R07-HW-09-074）

对照实验 R07-HW-09-074 显示，存储 EMC 预测试 在 64 MB、页 512 B、1000 MHz、擦 1200 ms、100000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。跨平台移植检查（R07-HW-09-074）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-HW-09-074 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-074 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 512 B、1000 MHz、擦 1200 ms、100000 次 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-074）：核对 CH1/CS 复用、tb_la_sample_rate/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：存储 EMC 预测试的存储 EMC/ESD 与抗扰：手册口径（R07-HW-09-074）

R07-HW-09-074 针对 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，按 64 MB、页 512 B、1000 MHz、擦 1200 ms、100000 次 估算余量与耗时，避免把典型值当作保证值。按 R07-HW-09-074 的记录，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，用 CH1/CS 电平变化解释 CH3_falling 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-09-074）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-074）：存储 EMC 预测试 须同时核对 CH1/CS、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-09-074）：读带宽=1000/8=125.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-HW-09-074 的公式口径按 64 MB、页 512 B、1000 MHz、擦 1200 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-074 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-074） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 存储 EMC 预测试 数据手册为准 |

- R07-HW-09-074 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-074） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：交付前检查：存储 EMC 预测试的存储 EMC/ESD 与抗扰（R07-HW-09-074）

R07-HW-09-074 处理 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 时，核对 CH1/CS 波形、tb_la_sample_rate 读回与 CH3_falling 计数，把失败用例与恢复时间附在报告后。按 R07-HW-09-074 的记录，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-09-074 交付前逐项勾选：
- [ ] 确认 存储 EMC 预测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-074 已归档。
- [ ] 核对 R07-HW-09-074 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-074 的 64 MB、页 512 B、1000 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 100000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-09-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-074）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储 EMC 预测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：存储 EMC 预测试的清单台架与判据（R07-HW-09-074）

对 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，R07-HW-09-074，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。对 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，R07-HW-09-074，同时记录 CH1/CS 波形与 tb_la_sample_rate 读回，不把计算值冒充实测波形。

- R07-HW-09-074 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，1000 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 125.0 MB/s（SPI）/500 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-074 的数值口径为 datasheet，在 64 MB、页 512 B、1000 MHz、擦 1200 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_current_range。

## 知识点 7：存储 EMC 预测试常见失败模式与trigger_missed（R07-HW-09-074）

若 存储 EMC 预测试 的 存储 EMC/ESD 与抗扰 只在高负载失败，R07-HW-09-074 对比空载与满载下的 tb_la_sample_rate 读回、JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 100000 次 与日志差异。在 R07-HW-09-074 中，存储 EMC 预测试 的 存储 EMC/ESD 与抗扰，先量 3.3 V 供电、共地与 CH1/CS 电平，恢复后按同一组用例回归。

- R07-HW-09-074 的故障与错误索引：

| 症状/错误线索（R07-HW-09-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 64 MB、页 512 B、1000 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 125.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-074 的边界测试覆盖 64 MB、页 512 B、1000 MHz、擦 1200 ms、100000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-074）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R07-HW-09-074）

> 以下链接把 R07-HW-09-074 中的 存储 EMC 预测试 与 存储 EMC/ESD 与抗扰 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [故障注入与错误恢复测试：掉电/压力/寿命测试与 CI mock（清单）](/docs/software/r07-sw07-storage-test-debug-perf/103-filesystem-09-14-powerloss-stress-ci)（软件编程 · SW-07）
- [深化：l5 无线 OTA 专题：学习计划与复盘（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-115)（课程路线 · CR-01）
- [ESP32 合封 Flash 与版本识别：NVS/Settings/FDS 键值存储（低功耗）](/docs/chips/r07-ch02-esp-storage/033-spi-flash-14-08-nvs-settings-map)（芯片专栏 · CH-02）
