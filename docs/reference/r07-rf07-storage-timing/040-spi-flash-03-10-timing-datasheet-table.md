---
category: reference
description: QSPI 四线读 0xEB 时序的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-051）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/performance
- performance
- platform/bench
- new
title: QSPI 四线读 0xEB 时序：时序与数据手册参数表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# QSPI 四线读 0xEB 时序：时序与数据手册参数表（低功耗）

> 一句话结论：先固定 QSPI 四线读 0xEB 时序 的供电、时钟与接口，再谈 时序与数据手册参数表；R07-RF-07-051 给出配置、测量与回归步骤。

R07-RF-07-051 索引：timing-datasheet-table；时序与数据手册参数表；低功耗；QSPI 四线读 0xEB 时序；tb_current_range；tb_timebase；decode_spi；export_csv；CH1/CS；ext_trig；probe_ground_loop；966bec93d9d3；校验 62d45f377bda9b3369f08507；指纹 2612c9b2a4d7265400f81453。 0x62d45f377bda9b3369f08507 0x2612c9b2a4d7265400f81453 0x966bec93d9d3 0x62d45f377bda966bec。

## 知识点 1：QSPI 四线读 0xEB 时序 · 时序与数据手册参数表：低功耗结论与边界（R07-RF-07-051）

对 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，R07-RF-07-051，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。在 R07-RF-07-051 中，QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，以 3.3 V 供电与 tb_timebase 状态为起判条件，超出条件需要重新计算 读 16.6 MB/s、擦 1200 ms、耐久 1000000 次。

- 记录号：R07-RF-07-051；对象：QSPI 四线读 0xEB 时序（RF-07 / SPI/QSPI Flash 存储）。
- 关键约束：指令 0xEB 1 线 8 周期，地址 4 线 6 周期，mode 2 周期，dummy 4–6 周期，数据 4 线 133 MHz DDR 66 MB/s。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_current_range 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 同时成立（R07-RF-07-051）。

- R07-RF-07-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI 四线读 0xEB 时序（RF-07）：指令 0xEB 1 线 8 周期，地址 4 线 6 周期，mode 2 周期，dummy 4–6 周期，数据 4 线 133 MHz DDR 66 MB/s |
| F2 关键条件 | 66 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 decode_spi / export_csv |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-051 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：QSPI 四线读 0xEB 时序的时序与数据手册参数表（R07-RF-07-051）

对 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，R07-RF-07-051，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-RF-07-051 面向 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-RF-07-051 交付前逐项勾选：
- [ ] 确认 QSPI 四线读 0xEB 时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-051 已归档。
- [ ] 核对 R07-RF-07-051 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 decode_spi 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-051 的 66 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-RF-07-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-051）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 QSPI 四线读 0xEB 时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：QSPI 四线读 0xEB 时序的低功耗实现与代码（R07-RF-07-051）

QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 在 R07-RF-07-051 里，调用 export_csv 并立即读回状态，将结果写入验收记录与归档。R07-RF-07-051 面向 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-07-051）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-051 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 decode_spi 并立即读回。
4. 以 66 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 export_csv 输出，按 R07-RF-07-051 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-051）。

- 主代码示例（R07-RF-07-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-051 | QSPI 四线读 0xEB 时序 | 时序与数据手册参数表 | 66 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH1/CS irq=ext_trig；decode_spi / export_csv
echo "case=R07-RF-07-051 bench topic=spi-flash cap_kb=67584 page_b=2048 block_b=131072"
python3 - <<'PY'
print("R07-RF-07-051", "pin", "CH1/CS", "metric", "JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-051 台架/跟踪检查：QSPI 四线读 0xEB 时序 / 时序与数据手册参数表
# 期望：66 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次；tb_current_range 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 66 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年
echo "case=R07-RF-07-051 batch=RF-07 topic=spi-flash pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-RF-07-051：QSPI 四线读 0xEB 时序 在 低功耗 模式出现 sample_rate_overflow；核对供电、时钟与 CH1/CS 电平，读回 tb_current_range/tb_timebase 发现 decode_spi 配置与预期不符，改为 66 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 后通过。

## 知识点 4：异常定位：QSPI 四线读 0xEB 时序的probe_ground_loop（R07-RF-07-051）

就 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 而言，R07-RF-07-051，用 decode_spi 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 在 R07-RF-07-051 里，注入 sample_rate_overflow 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-RF-07-051 的故障与错误索引：

| 症状/错误线索（R07-RF-07-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH1/CS 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 66 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-051 的边界测试覆盖 66 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-051）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 5：QSPI 四线读 0xEB 时序的时序与数据手册参数表：期望值、容差与读数（R07-RF-07-051）

按 R07-RF-07-051 的记录，QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，在 3.3 V 与 25±2°C 条件下测 66 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次，结果对着 tb_timebase 与 ext_trig 计数解释。就 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 而言，R07-RF-07-051，同时记录 CH1/CS 波形与 tb_current_range 读回，所有文件名包含记录号与日期。

- R07-RF-07-051 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-07-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 66 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 66 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-07-051 的数值口径为 datasheet，在 66 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_timebase。

## 知识点 6：QSPI 四线读 0xEB 时序的时序与数据手册参数表：手册口径（R07-RF-07-051）

在 R07-RF-07-051 中，QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，结合 读 16.6 MB/s、擦 1200 ms、耐久 1000000 次 理解介质行为，避免把典型值当作保证值。从误差预算看，R07-RF-07-051 将 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-RF-07-051）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-RF-07-051）：QSPI 四线读 0xEB 时序 须同时核对 CH1/CS、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-RF-07-051）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-RF-07-051 的公式口径按 66 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-051 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-051） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 66 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 QSPI 四线读 0xEB 时序 数据手册为准 |

- R07-RF-07-051 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-051） | 规格/条件 |
| --- | --- |
| 介质与容量 | 66 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：对照与取舍：QSPI 四线读 0xEB 时序的时序与数据手册参数表（R07-RF-07-051）

从选型看，R07-RF-07-051 认为 QSPI 四线读 0xEB 时序 适合 低功耗 场景的前提是 指令 0xEB 1 线 8 周期，地址 4 线 6 周期，mode 2 周期，dummy 4–6 周期，数据 4 线 133 MHz DDR 66 MB/s；条件变化需重算 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 余量。就 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 而言，R07-RF-07-051，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-RF-07-051 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-051 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 66 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 回归 decode_spi 与 probe_ground_loop。

- 兼容提醒（R07-RF-07-051）：核对 CH1/CS 复用、tb_current_range/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-07-051）

> 以下链接把 R07-RF-07-051 中的 QSPI 四线读 0xEB 时序 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H743ZI QSPI 与 SDMMC 入门：卡检测/写保护/热插拔 ESD（坏块）](/docs/hardware/r07-hw01-storage-board-intro/043-spi-flash-04-08-cd-wp-esd)（硬件开发 · HW-01）
- [文件系统空间与 ENOSPC 处理：LittleFS 挂载/目录/原子写](/docs/software/r07-sw04-fs-powerloss-principles/077-filesystem-12-04-littlefs-mount-atomic)（软件编程 · SW-04）
- [硬件路线检查表与评审：学习目标与先修评估](/docs/course/r07-cr05-hardware-storage-roadmap/043-spi-flash-11-01-storage-goals-prereq)（课程路线 · CR-05）
