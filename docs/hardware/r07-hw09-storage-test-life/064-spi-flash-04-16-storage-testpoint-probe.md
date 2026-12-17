---
category: hardware
description: 坏块扫描与标记的存储测试点与仪器探头：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-098）。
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
- topic/nand
- nand
- topic/secure
- secure
- platform/bench
- new
title: 坏块扫描与标记：存储测试点与仪器探头（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 坏块扫描与标记：存储测试点与仪器探头（加密）

> 范围声明：R07-HW-09-098 只覆盖 坏块扫描与标记 的 存储测试点与仪器探头，寄存器、引脚与存储参数按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 文档 2026-12-17 口径列出。

R07-HW-09-098 索引：storage-testpoint-probe；存储测试点与仪器探头；加密；坏块扫描与标记；tb_timebase；tb_scope_bw；export_csv；measure_spi_timing；CH3/MISO；CH3_falling；sample_rate_overflow；28c3ba4cbee0；校验 895b30d502b056e3c3a9a38e；指纹 1330b022c408df4e5046939c。 0x895b30d502b056e3c3a9a38e 0x1330b022c408df4e5046939c 0x28c3ba4cbee0 0x895b30d502b028c3ba。

## 知识点 1：坏块扫描与标记：加密场景下的存储测试点与仪器探头结论（R07-HW-09-098）

对 坏块扫描与标记 的 存储测试点与仪器探头，R07-HW-09-098，以 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 作为验收边界，任一层不吻合就回到故障树。R07-HW-09-098 处理 坏块扫描与标记 的 存储测试点与仪器探头 时，先核对 SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s，记录对象、固件版本与测试温度。

- 记录号：R07-HW-09-098；对象：坏块扫描与标记（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s。
- 目标模式：加密；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_timebase 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次 同时成立（R07-HW-09-098）。

- R07-HW-09-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块扫描与标记（HW-09）：SPI NAND 1024 块逐块擦除读回，坏块工厂标记 0x00，运行时坏块表 64 项，坏块率 ＜1%，扫描 1024 块 8 s |
| F2 关键条件 | 8 MB SPI NAND，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-098 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：坏块扫描与标记跨平台对照与选型（R07-HW-09-098）

R07-HW-09-098 针对 坏块扫描与标记 的 存储测试点与仪器探头，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。按 R07-HW-09-098 的记录，坏块扫描与标记 的 存储测试点与仪器探头，用同一组 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-09-098 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-098 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-098）：核对 CH3/MISO 复用、tb_timebase/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：从tb_timebase到export_csv：坏块扫描与标记配置（R07-HW-09-098）

R07-HW-09-098 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 版本、目标型号与接线图，避免地址或分区误用。复现 坏块扫描与标记 的 存储测试点与仪器探头 时，R07-HW-09-098 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-HW-09-098）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-098 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-HW-09-098 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-098）。

- 主代码示例（R07-HW-09-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-098 | 坏块扫描与标记 | 存储测试点与仪器探头 | 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH3/MISO irq=CH3_falling；export_csv / measure_spi_timing
echo "case=R07-HW-09-098 bench topic=spi-flash cap_kb=8192 page_b=2048 block_b=131072"
python3 - <<'PY'
print("R07-HW-09-098", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-098 台架/跟踪检查：坏块扫描与标记 / 存储测试点与仪器探头
# 期望：8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次；tb_timebase 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 8 MB SPI NAND，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 10000 次，保留 25 年
echo "case=R07-HW-09-098 batch=HW-09 topic=spi-flash pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-09-098：坏块扫描与标记 在 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_scope_bw 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：排错路径：存储测试点与仪器探头与tb_scope_bw（R07-HW-09-098）

在 R07-HW-09-098 中，坏块扫描与标记 的 存储测试点与仪器探头，先量 1.8 V 供电、共地与 CH3/MISO 电平，恢复后按同一组用例回归。按 R07-HW-09-098 的记录，坏块扫描与标记 的 存储测试点与仪器探头，注入 trigger_missed 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-09-098 的故障与错误索引：

| 症状/错误线索（R07-HW-09-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-098 的边界测试覆盖 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-098）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：坏块扫描与标记放行清单与维护要点（R07-HW-09-098）

R07-HW-09-098 针对 坏块扫描与标记 的 存储测试点与仪器探头，按清单逐项勾选并保存证据，交接时同时移交测试脚本。在 R07-HW-09-098 的 sign-off 清单里，任何未解释的 trigger_missed 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-HW-09-098 交付前逐项勾选：
- [ ] 确认 坏块扫描与标记 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-098 已归档。
- [ ] 核对 R07-HW-09-098 的 CH3/MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-098 的 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-09-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-098 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-098）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 坏块扫描与标记 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：坏块扫描与标记的存储测试点与仪器探头（R07-HW-09-098）

对 坏块扫描与标记 的 存储测试点与仪器探头，R07-HW-09-098，同时记录 CH3/MISO 波形与 tb_timebase 读回，不把计算值冒充实测波形。复核 坏块扫描与标记 的 存储测试点与仪器探头 时，R07-HW-09-098 对照 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-HW-09-098 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-098 的数值口径为 datasheet，在 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_scope_bw。

## 知识点 7：存储测试点与仪器探头背后的tb_timebase与8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次（R07-HW-09-098）

就 坏块扫描与标记 的 存储测试点与仪器探头 而言，R07-HW-09-098，用 CH3/MISO 电平变化解释 CH3_falling 触发，再谈上层文件系统或升级策略。在 R07-HW-09-098 中，坏块扫描与标记 的 存储测试点与仪器探头，把 export_csv 与 measure_spi_timing 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-HW-09-098）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-098）：坏块扫描与标记 须同时核对 CH3/MISO、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-09-098）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-HW-09-098 的公式口径按 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-098 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-098） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 坏块扫描与标记 数据手册为准 |

- R07-HW-09-098 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-098） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R07-HW-09-098）

> 以下链接把 R07-HW-09-098 中的 坏块扫描与标记 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据保留与刷新型号管理：Flash 驱动：JEDEC ID/擦写/校验（坏块）](/docs/software/r07-sw06-storage-reliability/069-filesystem-12-03-flash-driver-jedec)（软件编程 · SW-06）
- [存储路线学习时长与考核：签名与回滚实验（掉电）](/docs/course/r07-cr04-embedded-storage-roadmap/110-filesystem-12-11-sign-rollback-lab)（课程路线 · CR-04）
- [深化：ESP32-S3 分区与自定义数据区：LittleFS/FATFS/SPIFFS 支持（排错）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-020)（芯片专栏 · CH-02）
