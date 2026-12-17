---
category: reference
description: SPI 模式 0/3 与采样边沿的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-018）。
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
- topic/nand
- nand
- platform/bench
- new
title: SPI 模式 0/3 与采样边沿：时序与数据手册参数表（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI 模式 0/3 与采样边沿：时序与数据手册参数表（坏块）

> 范围声明：R07-RF-07-018 只覆盖 SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表，寄存器、引脚与存储参数按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 文档 2026-12-17 口径列出。

R07-RF-07-018 索引：timing-datasheet-table；时序与数据手册参数表；坏块；SPI 模式 0/3 与采样边沿；tb_timebase；tb_scope_bw；capture_power_loss；measure_spi_timing；CH3/MISO；CH3_falling；trigger_missed；777aaee22785；校验 906ce27216ae3e883bb0e83d；指纹 3628795d37a50a64b38c5e27。 0x906ce27216ae3e883bb0e83d 0x3628795d37a50a64b38c5e27 0x777aaee22785 0x906ce27216ae777aae。

## 知识点 1：SPI 模式 0/3 与采样边沿的时序与数据手册参数表：坏块适用条件（R07-RF-07-018）

按 R07-RF-07-018 的记录，SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表，把 SPI 模式 0/3 与采样边沿 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。就 SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表 而言，R07-RF-07-018，以 3.3 V 供电与 tb_scope_bw 状态为起判条件，超出条件需要重新计算 读 6.2 MB/s、擦 600 ms、耐久 1000000 次。

- 记录号：R07-RF-07-018；对象：SPI 模式 0/3 与采样边沿（RF-07 / SPI/QSPI Flash 存储）。
- 关键约束：CPOL=0 CPHA=0 Mode0 上升沿采样，Mode3 下降沿，W25Q 支持 Mode0/3，STM32 配 CPHA=0/1 与 50 MHz 时序余量 8 ns。
- 目标模式：坏块；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_timebase 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-RF-07-018）。

- R07-RF-07-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI 模式 0/3 与采样边沿（RF-07）：CPOL=0 CPHA=0 Mode0 上升沿采样，Mode3 下降沿，W25Q 支持 Mode0/3，STM32 配 CPHA=0/1 与 50 MHz 时序余量 8 ns |
| F2 关键条件 | 128 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 capture_power_loss / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-018 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：SPI 模式 0/3 与采样边沿的时序与数据手册参数表（R07-RF-07-018）

R07-RF-07-018 处理 SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表 时，按 128 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 写入 tb_timebase 与 tb_scope_bw，确保重试与回退逻辑可复现。在 R07-RF-07-018 的 坏块 版本里，参数按 128 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-RF-07-018）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-018 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 capture_power_loss 并立即读回。
4. 以 128 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-RF-07-018 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-018）。

- 主代码示例（R07-RF-07-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-018 | SPI 模式 0/3 与采样边沿 | 时序与数据手册参数表 | 128 MB、页 512 B、50 MHz、擦 600 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH3/MISO irq=CH3_falling；capture_power_loss / measure_spi_timing
echo "case=R07-RF-07-018 bench topic=spi-flash cap_kb=131072 page_b=512 block_b=65536"
python3 - <<'PY'
print("R07-RF-07-018", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-018 台架/跟踪检查：SPI 模式 0/3 与采样边沿 / 时序与数据手册参数表
# 期望：128 MB、页 512 B、50 MHz、擦 600 ms、1000000 次；tb_timebase 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 probe_ground_loop，再记录 128 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年
echo "case=R07-RF-07-018 batch=RF-07 topic=spi-flash pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-RF-07-018：SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表 出现 trigger_missed，复现条件 128 MB、页 512 B、50 MHz、擦 600 ms、1000000 次；保存 tb_scope_bw 状态与 CH3/MISO 波形后排除外围，确认 capture_power_loss 返回值被忽略，补错误检查后通过。

## 知识点 3：SPI 模式 0/3 与采样边沿的坏块版本差异与兼容（R07-RF-07-018）

把 SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表 与其他方案对照时，R07-RF-07-018 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。R07-RF-07-018 处理 SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表 时，把 tb_timebase、tb_scope_bw 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-RF-07-018 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-018 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 回归 capture_power_loss 与 trigger_missed。

- 兼容提醒（R07-RF-07-018）：核对 CH3/MISO 复用、tb_timebase/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：SPI 模式 0/3 与采样边沿的时序与数据手册参数表：手册口径（R07-RF-07-018）

按 R07-RF-07-018 的记录，SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表，把 CPOL=0 CPHA=0 Mode0 上升沿采样，Mode3 下降沿，W25Q 支持 Mode0/3，STM32 配 CPHA=0/1 与 50 MHz 时序余量 8 ns 映射到块设备接口，确认 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 落在容差内。R07-RF-07-018 处理 SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表 时，结合 读 6.2 MB/s、擦 600 ms、耐久 1000000 次 理解介质行为，这样能解释 trigger_missed 的出现条件。

- 平台事实（R07-RF-07-018）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-RF-07-018）：SPI 模式 0/3 与采样边沿 须同时核对 CH3/MISO、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-RF-07-018）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-RF-07-018 的公式口径按 128 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-018 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-018） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SPI 模式 0/3 与采样边沿 数据手册为准 |

- R07-RF-07-018 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-018） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：SPI 模式 0/3 与采样边沿的时序与数据手册参数表：期望值、容差与读数（R07-RF-07-018）

R07-RF-07-018 针对 SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。复核 SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表 时，R07-RF-07-018 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-RF-07-018 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-07-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-07-018 的数值口径为 datasheet，在 128 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_scope_bw。

## 知识点 6：排错路径：时序与数据手册参数表与tb_scope_bw（R07-RF-07-018）

遇到 SPI 模式 0/3 与采样边沿 的 probe_ground_loop，R07-RF-07-018 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。按 R07-RF-07-018 的记录，SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表，先量 3.3 V 供电、共地与 CH3/MISO 电平，确认 CH3_falling 计数与事件数一致。

- R07-RF-07-018 的故障与错误索引：

| 症状/错误线索（R07-RF-07-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 128 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-018 的边界测试覆盖 128 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-018）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：SPI 模式 0/3 与采样边沿的坏块证据链与复盘（R07-RF-07-018）

对 SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表，R07-RF-07-018，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。按 R07-RF-07-018 的记录，SPI 模式 0/3 与采样边沿 的 时序与数据手册参数表，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-07-018 交付前逐项勾选：
- [ ] 确认 SPI 模式 0/3 与采样边沿 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-018 已归档。
- [ ] 核对 R07-RF-07-018 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 capture_power_loss 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-018 的 128 MB、页 512 B、50 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-RF-07-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-018）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SPI 模式 0/3 与采样边沿 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-07-018）

> 以下链接把 R07-RF-07-018 中的 SPI 模式 0/3 与采样边沿 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC Boot 分区与启动引脚：存储接口引脚与供电（长稳）](/docs/hardware/r07-hw04-sd-emmc-hardware/076-ota-10-01-storage-pin-power)（硬件开发 · HW-04）
- [POSIX open/read/write/pwrite 入门：写入放大与空间回收/GC（回滚）](/docs/software/r07-sw01-file-storage-programming/149-filesystem-01-12-write-amplification-gc)（软件编程 · SW-01）
- [深化：l0 起步阶段：错误排查与调试训练（对照）](/docs/course/cr-01-deepen/102-shenhua-obj01-asp08)（课程路线 · CR-01）
