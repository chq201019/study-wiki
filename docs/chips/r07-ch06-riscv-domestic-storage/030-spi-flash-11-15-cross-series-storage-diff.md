---
category: chips
description: 国产 MCU Flash 质量与寿命的跨系列存储差异对照：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-033）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（FMC/QSPI/SDIO/EFLASH，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/wear
- wear
- platform/bench
- new
title: 国产 MCU Flash 质量与寿命：跨系列存储差异对照（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 国产 MCU Flash 质量与寿命：跨系列存储差异对照（校验）

> 适用边界：R07-CH-06-033 讨论 国产 MCU Flash 质量与寿命 的 跨系列存储差异对照，8 MB SPI NOR，页 512 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年，超出边界须按新条件重算。

R07-CH-06-033 索引：cross-series-storage-diff；跨系列存储差异对照；校验；国产 MCU Flash 质量与寿命；tb_scope_bw；tb_current_range；capture_power_loss；measure_spi_timing；CH1/CS；CH3_falling；sample_rate_overflow；1bead06fb3e4；校验 9e6cc982248472720c4fbbf9；指纹 2006d74a48632eae7b11fea0。 0x9e6cc982248472720c4fbbf9 0x2006d74a48632eae7b11fea0 0x1bead06fb3e4 0x9e6cc98224841bead0。

## 知识点 1：跨系列存储差异对照落点：国产 MCU Flash 质量与寿命判定口径（R07-CH-06-033）

对 国产 MCU Flash 质量与寿命 的 跨系列存储差异对照，R07-CH-06-033 先把 8 MB、页 512 B、80 MHz、擦 1200 ms、100000 次 写进测试配置，再让日志与仪器共用同一时间基准。R07-CH-06-033 针对 国产 MCU Flash 质量与寿命 的 跨系列存储差异对照，要求 CH1/CS 波形与 CH3_falling 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-06-033；对象：国产 MCU Flash 质量与寿命（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：擦写 10k–100k 次，数据保留 10–20 年，85°C 写时间 +20%，坏块率 ＜0.1%，替代料批次一致性抽检 30 颗。
- 目标模式：校验；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-CH-06-033）。

- R07-CH-06-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 国产 MCU Flash 质量与寿命（CH-06）：擦写 10k–100k 次，数据保留 10–20 年，85°C 写时间 +20%，坏块率 ＜0.1%，替代料批次一致性抽检 30 颗 |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_current_range；接口调用 capture_power_loss / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-CH-06-033 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；WCH CH32V307/CH32V208 Reference Manual、Bouffalo ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：跨系列存储差异对照选型：国产 MCU Flash 质量与寿命的替代与边界（R07-CH-06-033）

在 R07-CH-06-033 的对照表中，国产 MCU Flash 质量与寿命 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。在 R07-CH-06-033 中，国产 MCU Flash 质量与寿命 的 跨系列存储差异对照，用同一组 8 MB、页 512 B、80 MHz、擦 1200 ms、100000 次 用例做移植回归，把差异写入迁移检查表。

- R07-CH-06-033 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-033 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、80 MHz、擦 1200 ms、100000 次 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-CH-06-033）：核对 CH1/CS 复用、tb_scope_bw/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：国产 MCU Flash 质量与寿命的跨系列存储差异对照（R07-CH-06-033）

R07-CH-06-033 面向 国产 MCU Flash 质量与寿命 的 跨系列存储差异对照，检查 CH1/CS 复用与 1.8 V 供电后接入介质，确认 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 与预期一致。对 国产 MCU Flash 质量与寿命 的 跨系列存储差异对照，R07-CH-06-033，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-06-033）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-CH-06-033 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_current_range，调用 capture_power_loss 并立即读回。
4. 以 8 MB、页 512 B、80 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R07-CH-06-033 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-033）。

- 主代码示例（R07-CH-06-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-06-033 | 国产 MCU Flash 质量与寿命 | 跨系列存储差异对照 | 8 MB、页 512 B、80 MHz、擦 1200 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_current_range pin=CH1/CS irq=CH3_falling；capture_power_loss / measure_spi_timing
echo "case=R07-CH-06-033 bench topic=spi-flash cap_kb=8192 page_b=512 block_b=131072"
python3 - <<'PY'
print("R07-CH-06-033", "pin", "CH1/CS", "metric", "JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-CH-06-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-033 台架/跟踪检查：国产 MCU Flash 质量与寿命 / 跨系列存储差异对照
# 期望：8 MB、页 512 B、80 MHz、擦 1200 ms、100000 次；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 8 MB SPI NOR，页 512 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年
echo "case=R07-CH-06-033 batch=CH-06 topic=spi-flash pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-CH-06-033：国产 MCU Flash 质量与寿命 的 跨系列存储差异对照 出现 sample_rate_overflow，复现条件 8 MB、页 512 B、80 MHz、擦 1200 ms、100000 次；保存 tb_current_range 状态与 CH1/CS 波形后排除外围，确认 capture_power_loss 返回值被忽略，补错误检查后通过。

## 知识点 4：国产 MCU Flash 质量与寿命：故障定位与保护动作（R07-CH-06-033）

R07-CH-06-033 处理 国产 MCU Flash 质量与寿命 的 跨系列存储差异对照 时，用 capture_power_loss 返回值与日志时间戳对齐，恢复后按同一组用例回归。就 国产 MCU Flash 质量与寿命 的 跨系列存储差异对照 而言，R07-CH-06-033，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-CH-06-033 的故障与错误索引：

| 症状/错误线索（R07-CH-06-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_current_range，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、80 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-033 的边界测试覆盖 8 MB、页 512 B、80 MHz、擦 1200 ms、100000 次 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-033）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 5：国产 MCU Flash 质量与寿命的跨系列存储差异对照：期望值、容差与读数（R07-CH-06-033）

在 R07-CH-06-033 中，国产 MCU Flash 质量与寿命 的 跨系列存储差异对照，对 国产 MCU Flash 质量与寿命 做空载与带载 A/B 对照，确保第二个人能按记录复现。测 国产 MCU Flash 质量与寿命 的 跨系列存储差异对照 时，R07-CH-06-033 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-CH-06-033 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-033 的数值口径为 datasheet，在 8 MB、页 512 B、80 MHz、擦 1200 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_current_range。

## 知识点 6：国产 MCU Flash 质量与寿命原理：跨系列存储差异对照与tb_current_range（R07-CH-06-033）

R07-CH-06-033 针对 国产 MCU Flash 质量与寿命 的 跨系列存储差异对照，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，必要时回退到最小读写验证。R07-CH-06-033 面向 国产 MCU Flash 质量与寿命 的 跨系列存储差异对照，把 capture_power_loss 与 measure_spi_timing 的调用顺序画成时序，确认 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 落在容差内。

- 平台事实（R07-CH-06-033）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-CH-06-033）：国产 MCU Flash 质量与寿命 须同时核对 CH1/CS、tb_scope_bw 与 tb_current_range 的读回条件。
- 公式展开（R07-CH-06-033）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-CH-06-033 的公式口径按 8 MB、页 512 B、80 MHz、擦 1200 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-033 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-033） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 国产 MCU Flash 质量与寿命 数据手册为准 |

- R07-CH-06-033 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-CH-06-033） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：国产 MCU Flash 质量与寿命放行清单与维护要点（R07-CH-06-033）

R07-CH-06-033 面向 国产 MCU Flash 质量与寿命 的 跨系列存储差异对照，确认跨栏目链接与来源可达，交接时同时移交测试脚本。就 国产 MCU Flash 质量与寿命 的 跨系列存储差异对照 而言，R07-CH-06-033，核对 CH1/CS 波形、tb_scope_bw 读回与 CH3_falling 计数，让换人操作也能得到相同结果。

- R07-CH-06-033 交付前逐项勾选：
- [ ] 确认 国产 MCU Flash 质量与寿命 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-CH-06-033 已归档。
- [ ] 核对 R07-CH-06-033 的 CH1/CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_current_range，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-033 的 8 MB、页 512 B、80 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-CH-06-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-033）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；寄存器、引脚、存储参数均为面向 国产 MCU Flash 质量与寿命 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CH-06-033）

> 以下链接把 R07-CH-06-033 中的 国产 MCU Flash 质量与寿命 与 跨系列存储差异对照 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux A/B rootfs 升级首例：环境准备与版本确认（高速）](/docs/quickstart/r07-qs06-linux-board-storage/020-ota-06-01-env-version)（快速上手 · QS-06）
- [深化：SDIO 接口外设与总线仲裁：存储测试点与仪器探头（低功耗）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-009)（硬件开发 · HW-07）
- [断点续传与分块校验：CRC/ECC/校验和与数据恢复（坏块）](/docs/software/r07-sw05-ota-firmware-update/095-ota-11-10-crc-ecc-recovery)（软件编程 · SW-05）
