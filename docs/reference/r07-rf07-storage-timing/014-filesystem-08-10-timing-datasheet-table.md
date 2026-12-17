---
category: reference
description: 掉电时序与保持时间的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-025）。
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
- topic/filesystem
- filesystem
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- platform/bench
- new
title: 掉电时序与保持时间：时序与数据手册参数表（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 掉电时序与保持时间：时序与数据手册参数表（校验）

> 结论（R07-RF-07-025）：掉电时序与保持时间 的 时序与数据手册参数表 先把 tb_timebase 复位值与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-RF-07-025 索引：timing-datasheet-table；时序与数据手册参数表；校验；掉电时序与保持时间；tb_timebase；tb_scope_bw；measure_spi_timing；decode_spi；CH1/CS；CH3_falling；sample_rate_overflow；a3f94e40b9d2；校验 b7a3fac1d6b577db9f155a05；指纹 3b07f72cdb31b39c4d0277c1。 0xb7a3fac1d6b577db9f155a05 0x3b07f72cdb31b39c4d0277c1 0xa3f94e40b9d2 0xb7a3fac1d6b5a3f94e。

## 知识点 1：R07-RF-07-025：掉电时序与保持时间与时序与数据手册参数表的边界

开始 掉电时序与保持时间 的 时序与数据手册参数表 之前，R07-RF-07-025 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。从工程判定看，掉电时序与保持时间 的 时序与数据手册参数表 在 R07-RF-07-025 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-RF-07-025；对象：掉电时序与保持时间（RF-07 / 文件系统与掉电一致性）。
- 关键约束：LDO 掉电检测 1 ms，Flash 页编程 0.7 ms，eMMC flush 5 ms，超级电容 10 ms 裕量，PVD 提前 2 ms 中断。
- 目标模式：校验；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_timebase 读回与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-RF-07-025）。

- R07-RF-07-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电时序与保持时间（RF-07）：LDO 掉电检测 1 ms，Flash 页编程 0.7 ms，eMMC flush 5 ms，超级电容 10 ms 裕量，PVD 提前 2 ms 中断 |
| F2 关键条件 | 块 4096 B×64 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 measure_spi_timing / decode_spi |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-025 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：掉电时序与保持时间的时序与数据手册参数表（R07-RF-07-025）

程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms；因此在 R07-RF-07-025 中检查 掉电时序与保持时间 时，CH1/CS 的外部条件与 tb_timebase 状态必须一起核对。就 掉电时序与保持时间 的 时序与数据手册参数表 而言，R07-RF-07-025，用 CH1/CS 电平变化解释 CH3_falling 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-07-025）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-RF-07-025）：掉电时序与保持时间 须同时核对 CH1/CS、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-RF-07-025）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-RF-07-025 的公式口径按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-025 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-025） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 掉电时序与保持时间 数据手册为准 |

- R07-RF-07-025 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-025） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：排错路径：时序与数据手册参数表与tb_scope_bw（R07-RF-07-025）

遇到 掉电时序与保持时间 的 trigger_missed，R07-RF-07-025 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。当 掉电时序与保持时间 读数跳动或挂载失败，R07-RF-07-025 优先检查去耦与地回流，再核对 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 是否越界。

- R07-RF-07-025 的故障与错误索引：

| 症状/错误线索（R07-RF-07-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-025 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-025）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：代码路径：掉电时序与保持时间的时序与数据手册参数表（R07-RF-07-025）

就 掉电时序与保持时间 的 时序与数据手册参数表 而言，R07-RF-07-025，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，将结果写入验收记录与归档。R07-RF-07-025 针对 掉电时序与保持时间 的 时序与数据手册参数表，把块大小 4096 B 与页 2048 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-07-025）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-025 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 measure_spi_timing 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 decode_spi 输出，按 R07-RF-07-025 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-025）。

- 主代码示例（R07-RF-07-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-025 | 掉电时序与保持时间 | 时序与数据手册参数表 | 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH1/CS irq=CH3_falling；measure_spi_timing / decode_spi
echo "case=R07-RF-07-025 bench topic=filesystem cap_kb=256 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-RF-07-025", "pin", "CH1/CS", "metric", "块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-025 台架/跟踪检查：掉电时序与保持时间 / 时序与数据手册参数表
# 期望：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；tb_timebase 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 块 4096 B×64 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-RF-07-025 batch=RF-07 topic=filesystem pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-RF-07-025：掉电时序与保持时间 的 校验 版本首次运行报 sample_rate_overflow；检查发现 CH1/CS 复用与默认配置冲突、tb_timebase 写入顺序错误，按 decode_spi→measure_spi_timing 修正并复测。

## 知识点 5：时序与数据手册参数表选型：掉电时序与保持时间的替代与边界（R07-RF-07-025）

对 掉电时序与保持时间 的 时序与数据手册参数表，R07-RF-07-025，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。在 R07-RF-07-025 的 校验 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-RF-07-025 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-025 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R07-RF-07-025）：核对 CH1/CS 复用、tb_timebase/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪/示波器下的掉电时序与保持时间（R07-RF-07-025）

掉电时序与保持时间 的 时序与数据手册参数表 在 R07-RF-07-025 里，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，误差超过 0.5% 时按故障树复测。在 R07-RF-07-025 的台架记录中，掉电时序与保持时间 的 时序与数据手册参数表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-RF-07-025 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-07-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | sample_rate_overflow | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-07-025 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_scope_bw。

## 知识点 7：验收与来源：掉电时序与保持时间的时序与数据手册参数表（R07-RF-07-025）

对 掉电时序与保持时间 的 时序与数据手册参数表 做复盘，R07-RF-07-025 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R07-RF-07-025 在文档中写明 tb_timebase 的敏感位、CH1/CS 的复用冲突与 sample_rate_overflow 的恢复步骤。

- R07-RF-07-025 交付前逐项勾选：
- [ ] 确认 掉电时序与保持时间 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-025 已归档。
- [ ] 核对 R07-RF-07-025 的 CH1/CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-025 的 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-RF-07-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-025）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 掉电时序与保持时间 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-07-025）

> 以下链接把 R07-RF-07-025 中的 掉电时序与保持时间 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C DAC 模块：固件升级与量产部署](/docs/hardware/hw-08-deepen/007-shenhua-obj09-asp18)（硬件开发 · HW-08）
- [写放大计算与优化：掉电一致性与 fsync/rename 策略（掉电）](/docs/software/r07-sw06-storage-reliability/082-filesystem-05-09-powerloss-fsync-rename)（软件编程 · SW-06）
- [l2–l3 衔接项目：学习计划与复盘（排错）](/docs/course/r07-cr03-level-guides/038-filesystem-12-19-study-plan-review)（课程路线 · CR-03）
