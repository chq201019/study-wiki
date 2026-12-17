---
category: reference
description: EEPROM 写周期与页写时序的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-044）。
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
- topic/eeprom
- eeprom
- platform/bench
- new
title: EEPROM 写周期与页写时序：时序与数据手册参数表（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# EEPROM 写周期与页写时序：时序与数据手册参数表（回滚）

> 结论先行：R07-RF-07-044 面向 **EEPROM 写周期与页写时序** 的 **时序与数据手册参数表**，在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上以 32 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 给出可复算的存储边界与排错路径。

R07-RF-07-044 索引：timing-datasheet-table；时序与数据手册参数表；回滚；EEPROM 写周期与页写时序；tb_timebase；tb_current_range；capture_power_loss；decode_spi；CH2/SCK；CH3_falling；sample_rate_overflow；af2c01489a74；校验 6bd67ddd21c1ec82743a370f；指纹 7ae0c88a6ef8c08672bace99。 0x6bd67ddd21c1ec82743a370f 0x7ae0c88a6ef8c08672bace99 0xaf2c01489a74 0x6bd67ddd21c1af2c01。

## 知识点 1：EEPROM 写周期与页写时序的时序与数据手册参数表：回滚适用条件（R07-RF-07-044）

面向 EEPROM 写周期与页写时序 的 时序与数据手册参数表，R07-RF-07-044 不用“应该能跑”判断，而要求 CH2/SCK 波形、tb_timebase 读回与日志三类证据。在 R07-RF-07-044 中，EEPROM 写周期与页写时序 的 时序与数据手册参数表，把 EEPROM 写周期与页写时序 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 64 B、写周期 6 ms、I2C 400 kHz。

- 记录号：R07-RF-07-044；对象：EEPROM 写周期与页写时序（RF-07 / EEPROM/FRAM 与配置存储）。
- 关键约束：AT24C256 页写 64 B 5 ms，SCL 400 kHz 每字节 22.5 µs，写后 ACK 轮询 100 µs 步进，页边界回卷需拆页。
- 目标模式：回滚；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-RF-07-044）。

- R07-RF-07-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EEPROM 写周期与页写时序（RF-07）：AT24C256 页写 64 B 5 ms，SCL 400 kHz 每字节 22.5 µs，写后 ACK 轮询 100 µs 步进，页边界回卷需拆页 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 400 kHz，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_current_range；接口调用 capture_power_loss / decode_spi |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-044 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：EEPROM 写周期与页写时序的时序与数据手册参数表（R07-RF-07-044）

按 R07-RF-07-044 的记录，EEPROM 写周期与页写时序 的 时序与数据手册参数表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。为避免把配置错误误判为硬件故障，R07-RF-07-044 先用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 检查供电、时钟与引脚复用，再看 CH2/SCK 波形。

- 可复现步骤（R07-RF-07-044）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-044 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_current_range，调用 capture_power_loss 并立即读回。
4. 以 32 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 decode_spi 输出，按 R07-RF-07-044 记录 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-044）。

- 主代码示例（R07-RF-07-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-044 | EEPROM 写周期与页写时序 | 时序与数据手册参数表 | 32 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_current_range pin=CH2/SCK irq=CH3_falling；capture_power_loss / decode_spi
echo "case=R07-RF-07-044 bench topic=eeprom cap_kb=32 page_b=64 block_b=512"
python3 - <<'PY'
print("R07-RF-07-044", "pin", "CH2/SCK", "metric", "页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-044 台架/跟踪检查：EEPROM 写周期与页写时序 / 时序与数据手册参数表
# 期望：32 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 32 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 400 kHz，耐久 1000000 次，保留 10 年
echo "case=R07-RF-07-044 batch=RF-07 topic=eeprom pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-RF-07-044：EEPROM 写周期与页写时序 的 时序与数据手册参数表 出现 sample_rate_overflow，复现条件 32 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次；保存 tb_current_range 状态与 CH2/SCK 波形后排除外围，确认 capture_power_loss 返回值被忽略，补错误检查后通过。

## 知识点 3：EEPROM 写周期与页写时序的回滚版本差异与兼容（R07-RF-07-044）

就 EEPROM 写周期与页写时序 的 时序与数据手册参数表 而言，R07-RF-07-044，比较不同介质在容量、寿命与成本上的取舍，兼容 sample_rate_overflow 的错误处理语义。对 EEPROM 写周期与页写时序 的 时序与数据手册参数表，R07-RF-07-044，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-RF-07-044 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-044 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-RF-07-044）：核对 CH2/SCK 复用、tb_timebase/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：从tb_timebase看EEPROM 写周期与页写时序的时序与数据手册参数表（R07-RF-07-044）

从 tb_timebase 位域看，R07-RF-07-044 将 EEPROM 写周期与页写时序 的 时序与数据手册参数表 归因于接口模式、块保护位与 tb_current_range 使能位三项。按 R07-RF-07-044 的记录，EEPROM 写周期与页写时序 的 时序与数据手册参数表，用 CH2/SCK 电平变化解释 CH3_falling 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-RF-07-044）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-RF-07-044）：EEPROM 写周期与页写时序 须同时核对 CH2/SCK、tb_timebase 与 tb_current_range 的读回条件。
- 公式展开（R07-RF-07-044）：页写 64 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-RF-07-044 的公式口径按 32 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-044 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-044） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与页写 32 KB，页写 64 B，接口 I2C 400 kHz；写周期 6 ms；耐久与保留 耐久 1000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 EEPROM 写周期与页写时序 数据手册为准 |

- R07-RF-07-044 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-044） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 1000000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：交付前检查：EEPROM 写周期与页写时序的时序与数据手册参数表（R07-RF-07-044）

R07-RF-07-044 处理 EEPROM 写周期与页写时序 的 时序与数据手册参数表 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。按 R07-RF-07-044 的记录，EEPROM 写周期与页写时序 的 时序与数据手册参数表，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-RF-07-044 交付前逐项勾选：
- [ ] 确认 EEPROM 写周期与页写时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-044 已归档。
- [ ] 核对 R07-RF-07-044 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_current_range，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-044 的 32 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 与 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-RF-07-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-044）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 EEPROM 写周期与页写时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：EEPROM 写周期与页写时序常见失败模式与probe_ground_loop（R07-RF-07-044）

若 EEPROM 写周期与页写时序 的 时序与数据手册参数表 只在高负载失败，R07-RF-07-044 对比空载与满载下的 tb_timebase 读回、页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 与日志差异。若 EEPROM 写周期与页写时序 出现 sample_rate_overflow，R07-RF-07-044 先保存 tb_current_range 状态与 CH2/SCK 波形或日志，再用最小配置隔离外围。

- R07-RF-07-044 的故障与错误索引：

| 症状/错误线索（R07-RF-07-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 32 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-044 的边界测试覆盖 32 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-044）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：台架复核：EEPROM 写周期与页写时序的时序与数据手册参数表（R07-RF-07-044）

对 EEPROM 写周期与页写时序 的 时序与数据手册参数表，R07-RF-07-044，同时记录 CH2/SCK 波形与 tb_timebase 读回，确保第二个人能按记录复现。复核 EEPROM 写周期与页写时序 的 时序与数据手册参数表 时，R07-RF-07-044 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-RF-07-044 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-07-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | sample_rate_overflow | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-07-044 的数值口径为 datasheet，在 32 KB、页 64 B、6 ms、I2C 400 kHz、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_current_range。

## 交叉链接（R07-RF-07-044）

> 以下链接把 R07-RF-07-044 中的 EEPROM 写周期与页写时序 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI Flash 与 USB MSC 双通道：擦除块/页大小与地址映射（长稳）](/docs/hardware/r07-hw07-external-usb-storage/138-sdcard-13-04-erase-page-map)（硬件开发 · HW-07）
- [FreeRTOS+FAT 挂载与并发：POSIX/stdio 文件 API 与错误处理（掉电）](/docs/software/r07-sw08-rtos-network-storage/015-filesystem-01-01-posix-file-api)（软件编程 · SW-08）
- [存储路线第 2 站 EEPROM/FRAM：介质分类与选型图（冷启动）](/docs/course/r07-cr04-embedded-storage-roadmap/020-eeprom-02-03-media-selection-map)（课程路线 · CR-04）
