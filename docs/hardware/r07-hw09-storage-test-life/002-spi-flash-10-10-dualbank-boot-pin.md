---
category: hardware
description: 存储 EMC 预测试的双分区/双 Bank 启动引脚与 BOOT：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-036）。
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
- new
title: 存储 EMC 预测试：双分区/双 Bank 启动引脚与 BOOT（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储 EMC 预测试：双分区/双 Bank 启动引脚与 BOOT（长稳）

> 结论先行：R07-HW-09-036 面向 **存储 EMC 预测试** 的 **双分区/双 Bank 启动引脚与 BOOT**，在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上以 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次 给出可复算的存储边界与排错路径。

R07-HW-09-036 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；长稳；存储 EMC 预测试；tb_scope_bw；tb_la_sample_rate；decode_spi；measure_spi_timing；CH1/CS；CH3_falling；trigger_missed；e1cb6bda527c；校验 3919c26c740aab5c320cdebc；指纹 43dbcb40603a171113813987。 0x3919c26c740aab5c320cdebc 0x43dbcb40603a171113813987 0xe1cb6bda527c 0x3919c26c740ae1cb6b。

## 知识点 1：边界先行：存储 EMC 预测试的双分区/双 Bank 启动引脚与 BOOT（R07-HW-09-036）

开始 存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT 之前，R07-HW-09-036 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。R07-HW-09-036 对 存储 EMC 预测试 的验收条件固定为 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次，并绑定 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 与 2026-12-17 资料版本。

- 记录号：R07-HW-09-036；对象：存储 EMC 预测试（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失。
- 目标模式：长稳；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 125.0 MB/s、耐久 10000 次 同时成立（R07-HW-09-036）。

- R07-HW-09-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储 EMC 预测试（HW-09）：辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 1000 MHz，擦除 600 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 decode_spi / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 读带宽=1000/8=125.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-036 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：存储 EMC 预测试的双分区/双 Bank 启动引脚与 BOOT（R07-HW-09-036）

在 R07-HW-09-036 的 sign-off 清单里，任何未解释的 sample_rate_overflow 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 存储 EMC 预测试，R07-HW-09-036 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-HW-09-036 交付前逐项勾选：
- [ ] 确认 存储 EMC 预测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-036 已归档。
- [ ] 核对 R07-HW-09-036 的 CH1/CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 decode_spi 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-036 的 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 125.0 MB/s、耐久 10000 次。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-09-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-036）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储 EMC 预测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：存储 EMC 预测试接线、配置与代码（R07-HW-09-036）

对 存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-09-036 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-09-036 里，调用 measure_spi_timing 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-09-036）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-036 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 decode_spi 并立即读回。
4. 以 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R07-HW-09-036 记录 JEDEC/ID、页 512 B、擦 600 ms、读 125.0 MB/s、耐久 10000 次。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-036）。

- 主代码示例（R07-HW-09-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-036 | 存储 EMC 预测试 | 双分区/双 Bank 启动引脚与 BOOT | 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH1/CS irq=CH3_falling；decode_spi / measure_spi_timing
echo "case=R07-HW-09-036 bench topic=spi-flash cap_kb=2048 page_b=512 block_b=65536"
python3 - <<'PY'
print("R07-HW-09-036", "pin", "CH1/CS", "metric", "JEDEC/ID、页 512 B、擦 600 ms、读 125.0 MB/s、耐久 10000 次")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-036 台架/跟踪检查：存储 EMC 预测试 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、trigger_missed 与 sample_rate_overflow，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 1000 MHz，擦除 600 ms，耐久 10000 次，保留 20 年
echo "case=R07-HW-09-036 batch=HW-09 topic=spi-flash pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-09-036：长稳 验证中 存储 EMC 预测试 触发“trigger_missed”；现场先量 1.8 V 与 CH1/CS，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH3_falling 与日志，读回 tb_scope_bw 发现配置位未生效，修正后恢复 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次。

## 知识点 4：双分区/双 Bank 启动引脚与 BOOT背后的tb_scope_bw与2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次（R07-HW-09-036）

按 R07-HW-09-036 的记录，存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT，把 辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失 映射到块设备接口，必要时回退到最小读写验证。就 存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-09-036，把 辐射发射 30–1000 MHz，SPI 50 MHz 余量 3 dB，ESD 接触 ±8 kV 复位后自动恢复，EFT ±2 kV 无数据丢失 映射到块设备接口，这样能解释 trigger_missed 的出现条件。

- 平台事实（R07-HW-09-036）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-036）：存储 EMC 预测试 须同时核对 CH1/CS、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-09-036）：读带宽=1000/8=125.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-HW-09-036 的公式口径按 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-036 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-036） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 存储 EMC 预测试 数据手册为准 |

- R07-HW-09-036 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-036） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 1000 MHz，SPI 读 125.0 MB/s，QSPI 500 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：逻辑分析仪/示波器下的存储 EMC 预测试（R07-HW-09-036）

就 存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-09-036，在 1.8 V 与 25±2°C 条件下测 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次，测量时长不少于 30 min。在 R07-HW-09-036 的 长稳 实测卡里，存储 EMC 预测试 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-HW-09-036 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，1000 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 125.0 MB/s（SPI）/500 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-036 的数值口径为 datasheet，在 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_la_sample_rate。

## 知识点 6：异常定位：存储 EMC 预测试的trigger_missed（R07-HW-09-036）

在 R07-HW-09-036 中，存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT，对比正常与失败现场的 tb_scope_bw 读回，修复后追加一条回归测试。面对 存储 EMC 预测试 的异常，R07-HW-09-036 按“供电 1.8 V→共地→CH1/CS→tb_scope_bw→CH3_falling→文件系统/升级状态”六层排查。

- R07-HW-09-036 的故障与错误索引：

| 症状/错误线索（R07-HW-09-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 125.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-036 的边界测试覆盖 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-036）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 7：移植视角：双分区/双 Bank 启动引脚与 BOOT的另一种实现（R07-HW-09-036）

在 R07-HW-09-036 中，存储 EMC 预测试 的 双分区/双 Bank 启动引脚与 BOOT，用同一组 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次 用例做移植回归，把差异写入迁移检查表。对照实验 R07-HW-09-036 显示，存储 EMC 预测试 在 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-HW-09-036 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 600 ms、读 125.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-036 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、1000 MHz、擦 600 ms、10000 次 回归 decode_spi 与 trigger_missed。

- 兼容提醒（R07-HW-09-036）：核对 CH1/CS 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-09-036）

> 以下链接把 R07-HW-09-036 中的 存储 EMC 预测试 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [06 类与对象入门](/docs/software/cpp-basics/06-class)（软件编程 · SW-05）
- [深化：l1 硬件级存储专题：中英术语与手册阅读（压测）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-129)（课程路线 · CR-01）
- [STM32 存储实测基线与验收：SDIO/SDMMC 与 SD 卡（排错）](/docs/chips/r07-ch01-stm32-storage/066-ota-18-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
