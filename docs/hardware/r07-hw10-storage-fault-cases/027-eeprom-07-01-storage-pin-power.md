---
category: hardware
description: EEPROM I2C NAK 写入失败的存储接口引脚与供电：面向 HW-10 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-044）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-10
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nand
- nand
- platform/bench
- new
title: EEPROM I2C NAK 写入失败：存储接口引脚与供电（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# EEPROM I2C NAK 写入失败：存储接口引脚与供电（坏块）

> 实测导向（R07-HW-10-044）：EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 采用 calculated 口径，数值条件为 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次，禁止把计算值当实测。

R07-HW-10-044 索引：storage-pin-power；存储接口引脚与供电；坏块；EEPROM I2C NAK 写入失败；tb_la_sample_rate；tb_current_range；decode_spi；export_csv；CH3/MISO；CH3_falling；sample_rate_overflow；2002c8c47f45；校验 6449397ed991cad554f13bec；指纹 00b75da3c6d41ad1ae0a500a。 0x6449397ed991cad554f13bec 0x00b75da3c6d41ad1ae0a500a 0x2002c8c47f45 0x6449397ed9912002c8。

## 知识点 1：R07-HW-10-044：EEPROM I2C NAK 写入失败与存储接口引脚与供电的边界

记录号 R07-HW-10-044 把 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 与 HW-10 绑定，要求每个结论可追溯到型号、固件版本与 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次。按 R07-HW-10-044 的记录，EEPROM I2C NAK 写入失败 的 存储接口引脚与供电，先固定 CH3/MISO 电平与 tb_la_sample_rate 复位值，与 sample_rate_overflow 的恢复路径一并检查。

- 记录号：R07-HW-10-044；对象：EEPROM I2C NAK 写入失败（HW-10 / EEPROM/FRAM 与配置存储）。
- 关键约束：AT24C256 页写跨页 64 B 回卷覆盖，连续写 70 B 后读回错位，按页拆分并等待 5 ms 写周期后通过。
- 目标模式：坏块；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-HW-10-044）。

- R07-HW-10-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EEPROM I2C NAK 写入失败（HW-10）：AT24C256 页写跨页 64 B 回卷覆盖，连续写 70 B 后读回错位，按页拆分并等待 5 ms 写周期后通过 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 decode_spi / export_csv |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-044 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：EEPROM I2C NAK 写入失败的存储接口引脚与供电（R07-HW-10-044）

对 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电，R07-HW-10-044，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 在 R07-HW-10-044 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-10-044 交付前逐项勾选：
- [ ] 确认 EEPROM I2C NAK 写入失败 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-044 已归档。
- [ ] 核对 R07-HW-10-044 的 CH3/MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 decode_spi 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-044 的 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-10-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-044 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-044）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 EEPROM I2C NAK 写入失败 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：存储接口引脚与供电背后的tb_la_sample_rate与32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次（R07-HW-10-044）

EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 在 R07-HW-10-044 里，把 AT24C256 页写跨页 64 B 回卷覆盖，连续写 70 B 后读回错位，按页拆分并等待 5 ms 写周期后通过 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 在 R07-HW-10-044 里，从 tb_la_sample_rate 与 tb_current_range 的状态位入手，确认 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 落在容差内。

- 平台事实（R07-HW-10-044）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-10-044）：EEPROM I2C NAK 写入失败 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-10-044）：页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年。

- R07-HW-10-044 的公式口径按 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-10-044 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-044） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与页写 32 KB，页写 64 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 EEPROM I2C NAK 写入失败 数据手册为准 |

- R07-HW-10-044 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-044） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：代码路径：EEPROM I2C NAK 写入失败的存储接口引脚与供电（R07-HW-10-044）

R07-HW-10-044 面向 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电，检查 CH3/MISO 复用与 1.8 V 供电后接入介质，失败时按 sample_rate_overflow 分支记录现场。R07-HW-10-044 面向 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-10-044）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-044 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 decode_spi 并立即读回。
4. 以 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 export_csv 输出，按 R07-HW-10-044 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-044）。

- 主代码示例（R07-HW-10-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-044 | EEPROM I2C NAK 写入失败 | 存储接口引脚与供电 | 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH3/MISO irq=CH3_falling；decode_spi / export_csv
echo "case=R07-HW-10-044 bench topic=eeprom cap_kb=32 page_b=64 block_b=512"
python3 - <<'PY'
print("R07-HW-10-044", "pin", "CH3/MISO", "metric", "页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-044 台架/跟踪检查：EEPROM I2C NAK 写入失败 / 存储接口引脚与供电
# 期望：32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 25 年
echo "case=R07-HW-10-044 batch=HW-10 topic=eeprom pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-HW-10-044：EEPROM I2C NAK 写入失败 的 坏块 版本首次运行报 sample_rate_overflow；检查发现 CH3/MISO 复用与默认配置冲突、tb_la_sample_rate 写入顺序错误，按 export_csv→decode_spi 修正并复测。

## 知识点 5：异常定位：EEPROM I2C NAK 写入失败的sample_rate_overflow（R07-HW-10-044）

EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 在 R07-HW-10-044 里，注入 probe_ground_loop 检查保护与恢复动作，恢复后按同一组用例回归。R07-HW-10-044 面向 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电，先量 1.8 V 供电、共地与 CH3/MISO 电平，修复后追加一条回归测试。

- R07-HW-10-044 的故障与错误索引：

| 症状/错误线索（R07-HW-10-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-044 的边界测试覆盖 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-044）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 6：台架复核：EEPROM I2C NAK 写入失败的存储接口引脚与供电（R07-HW-10-044）

在 R07-HW-10-044 中，EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 读数同时导出 CSV 与截图，文件名包含记录号、日期与 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次。针对 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电，R07-HW-10-044 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-HW-10-044 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-10-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | sample_rate_overflow | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-10-044 的数值口径为 calculated，在 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 7：EEPROM I2C NAK 写入失败在寿命、速率与掉电间的权衡（R07-HW-10-044）

对 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电，R07-HW-10-044，用同一组 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 用例做移植回归，兼容 sample_rate_overflow 的错误处理语义。从 坏块 角度看，R07-HW-10-044 认为 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-HW-10-044 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-044 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 回归 decode_spi 与 sample_rate_overflow。

- 兼容提醒（R07-HW-10-044）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-10-044）

> 以下链接把 R07-HW-10-044 中的 EEPROM I2C NAK 写入失败 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust sequential-storage 键值存储：分区表与 NVS/配置存储（对照）](/docs/software/r07-sw02-rust-storage/139-eeprom-06-06-partition-nvs)（软件编程 · SW-02）
- [深化：l2 编程模型阶段：安全规范与操作边界（验收）](/docs/course/cr-01-deepen/030-shenhua-obj03-asp23)（课程路线 · CR-01）
- [深化：STM32F1 系列：量产烧录与产测（验收）](/docs/chips/ch-01-deepen/014-shenhua-obj02-asp24)（芯片专栏 · CH-01）
