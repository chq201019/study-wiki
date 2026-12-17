---
category: reference
description: 逻辑分析仪采样率与触发的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-062）。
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
- topic/performance
- performance
- platform/bench
- new
title: 逻辑分析仪采样率与触发：时序与数据手册参数表（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 逻辑分析仪采样率与触发：时序与数据手册参数表（校验）

> 记录 R07-RF-07-062：RF-07 的 逻辑分析仪采样率与触发 在 时序与数据手册参数表 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-RF-07-062 索引：timing-datasheet-table；时序与数据手册参数表；校验；逻辑分析仪采样率与触发；tb_timebase；tb_scope_bw；export_csv；measure_spi_timing；CH2/SCK；ext_trig；probe_ground_loop；2391c41d0979；校验 1a3268e1e6cbd919f5abf0a1；指纹 0b97cc606e31b3deb80c226b。 0x1a3268e1e6cbd919f5abf0a1 0x0b97cc606e31b3deb80c226b 0x2391c41d0979 0x1a3268e1e6cb2391c4。

## 知识点 1：逻辑分析仪采样率与触发：校验场景下的时序与数据手册参数表结论（R07-RF-07-062）

逻辑分析仪采样率与触发 的 时序与数据手册参数表 常见误区是把典型值当保证值；R07-RF-07-062 区分手册典型值、公式计算值与台架复核基线。把 逻辑分析仪采样率与触发 用于 校验 场景前，R07-RF-07-062 先界定边界：2 MB、页 256 B、50 MHz、擦 45 ms、100000 次，且 SPI 50 MHz 需 ≥200 MS/s 采样，SD 50 MHz 4 线需 8 通道 500 MS/s，触发 CS 下降沿，存储深度 64 MS。

- 记录号：R07-RF-07-062；对象：逻辑分析仪采样率与触发（RF-07 / SPI/QSPI Flash 存储）。
- 关键约束：SPI 50 MHz 需 ≥200 MS/s 采样，SD 50 MHz 4 线需 8 通道 500 MS/s，触发 CS 下降沿，存储深度 64 MS。
- 目标模式：校验；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-RF-07-062）。

- R07-RF-07-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 逻辑分析仪采样率与触发（RF-07）：SPI 50 MHz 需 ≥200 MS/s 采样，SD 50 MHz 4 线需 8 通道 500 MS/s，触发 CS 下降沿，存储深度 64 MS |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-062 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从ext_trig查逻辑分析仪采样率与触发的时序与数据手册参数表异常（R07-RF-07-062）

R07-RF-07-062 面向 逻辑分析仪采样率与触发 的 时序与数据手册参数表，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。对 逻辑分析仪采样率与触发 的 时序与数据手册参数表，R07-RF-07-062，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-RF-07-062 的故障与错误索引：

| 症状/错误线索（R07-RF-07-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH2/SCK 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、50 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-062 的边界测试覆盖 2 MB、页 256 B、50 MHz、擦 45 ms、100000 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-062）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 3：从tb_timebase看逻辑分析仪采样率与触发的时序与数据手册参数表（R07-RF-07-062）

按 R07-RF-07-062 的记录，逻辑分析仪采样率与触发 的 时序与数据手册参数表，从 tb_timebase 与 tb_scope_bw 的状态位入手，把结论写进 F6 公式行与基线表。逻辑分析仪采样率与触发 的 时序与数据手册参数表 在 R07-RF-07-062 里，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-RF-07-062）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-RF-07-062）：逻辑分析仪采样率与触发 须同时核对 CH2/SCK、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-RF-07-062）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-RF-07-062 的公式口径按 2 MB、页 256 B、50 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-062 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-062） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 逻辑分析仪采样率与触发 数据手册为准 |

- R07-RF-07-062 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-062） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：逻辑分析仪采样率与触发的校验实现与代码（R07-RF-07-062）

按 R07-RF-07-062 的记录，逻辑分析仪采样率与触发 的 时序与数据手册参数表，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，每改一个参数就保存前后波形。对 逻辑分析仪采样率与触发 的 时序与数据手册参数表，R07-RF-07-062，按 校验 模式组织配置与校验步骤，失败时按 probe_ground_loop 分支记录现场。

- 可复现步骤（R07-RF-07-062）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-062 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 2 MB、页 256 B、50 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R07-RF-07-062 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-062）。

- 主代码示例（R07-RF-07-062，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-062 | 逻辑分析仪采样率与触发 | 时序与数据手册参数表 | 2 MB、页 256 B、50 MHz、擦 45 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH2/SCK irq=ext_trig；export_csv / measure_spi_timing
echo "case=R07-RF-07-062 bench topic=spi-flash cap_kb=2048 page_b=256 block_b=4096"
python3 - <<'PY'
print("R07-RF-07-062", "pin", "CH2/SCK", "metric", "JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-062 台架/跟踪检查：逻辑分析仪采样率与触发 / 时序与数据手册参数表
# 期望：2 MB、页 256 B、50 MHz、擦 45 ms、100000 次；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 100000 次，保留 25 年
echo "case=R07-RF-07-062 batch=RF-07 topic=spi-flash pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-RF-07-062：逻辑分析仪采样率与触发 的 校验 版本首次运行报 probe_ground_loop；检查发现 CH2/SCK 复用与默认配置冲突、tb_timebase 写入顺序错误，按 measure_spi_timing→export_csv 修正并复测。

## 知识点 5：逻辑分析仪/示波器下的逻辑分析仪采样率与触发（R07-RF-07-062）

R07-RF-07-062 处理 逻辑分析仪采样率与触发 的 时序与数据手册参数表 时，用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 采样 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次，误差超过 1% 时按故障树复测。在 R07-RF-07-062 的台架记录中，逻辑分析仪采样率与触发 的 时序与数据手册参数表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-RF-07-062 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-07-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-07-062 的数值口径为 datasheet，在 2 MB、页 256 B、50 MHz、擦 45 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 6：交付前检查：逻辑分析仪采样率与触发的时序与数据手册参数表（R07-RF-07-062）

按 R07-RF-07-062 的记录，逻辑分析仪采样率与触发 的 时序与数据手册参数表，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。放行前（R07-RF-07-062）确认 逻辑分析仪采样率与触发 的 时序与数据手册参数表 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-RF-07-062 交付前逐项勾选：
- [ ] 确认 逻辑分析仪采样率与触发 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-062 已归档。
- [ ] 核对 R07-RF-07-062 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-062 的 2 MB、页 256 B、50 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-RF-07-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-062 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-062）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 逻辑分析仪采样率与触发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：时序与数据手册参数表的另一种实现（R07-RF-07-062）

从 校验 角度看，R07-RF-07-062 认为 逻辑分析仪采样率与触发 的 时序与数据手册参数表 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。对 逻辑分析仪采样率与触发 的 时序与数据手册参数表，R07-RF-07-062，检查 export_csv 与 measure_spi_timing 的超时单位与返回码，兼容 probe_ground_loop 的错误处理语义。

- R07-RF-07-062 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、ext_trig 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-062 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、50 MHz、擦 45 ms、100000 次 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R07-RF-07-062）：核对 CH2/SCK 复用、tb_timebase/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-07-062）

> 以下链接把 R07-RF-07-062 中的 逻辑分析仪采样率与触发 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [24LC512 与 I2C 上拉计算：存储测试点与仪器探头（满盘）](/docs/hardware/r07-hw03-eeprom-fram/023-eeprom-03-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [Linux swupdate 与 MQTT 触发：A/B 双分区与 OTA 状态机（校验）](/docs/software/r07-sw08-rtos-network-storage/110-ota-12-07-ab-ota-state)（软件编程 · SW-08）
- [硬件路线第 3 站 SD 卡槽设计：页/扇区/块边界实验（高速）](/docs/course/r07-cr05-hardware-storage-roadmap/087-sdcard-03-06-page-sector-lab)（课程路线 · CR-05）
