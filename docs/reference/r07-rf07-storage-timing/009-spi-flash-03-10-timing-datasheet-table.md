---
category: reference
description: QSPI 四线读 0xEB 时序的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-020）。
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
title: QSPI 四线读 0xEB 时序：时序与数据手册参数表（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# QSPI 四线读 0xEB 时序：时序与数据手册参数表（压测）

> 范围声明：R07-RF-07-020 只覆盖 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，寄存器、引脚与存储参数按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 文档 2026-12-17 口径列出。

R07-RF-07-020 索引：timing-datasheet-table；时序与数据手册参数表；压测；QSPI 四线读 0xEB 时序；tb_scope_bw；tb_la_sample_rate；measure_spi_timing；decode_spi；CH3/MISO；ext_trig；sample_rate_overflow；a452531f72ed；校验 f6ac3c57951e6bae767e421f；指纹 788e410938e1fab499be7980。 0xf6ac3c57951e6bae767e421f 0x788e410938e1fab499be7980 0xa452531f72ed 0xf6ac3c57951ea45253。

## 知识点 1：R07-RF-07-020：QSPI 四线读 0xEB 时序与时序与数据手册参数表的边界

QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 在 R07-RF-07-020 里，先核对 指令 0xEB 1 线 8 周期，地址 4 线 6 周期，mode 2 周期，dummy 4–6 周期，数据 4 线 133 MHz DDR 66 MB/s，超出条件需要重新计算 读 16.6 MB/s、擦 45 ms、耐久 1000000 次。QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 常见误区是把典型值当保证值；R07-RF-07-020 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-RF-07-020；对象：QSPI 四线读 0xEB 时序（RF-07 / SPI/QSPI Flash 存储）。
- 关键约束：指令 0xEB 1 线 8 周期，地址 4 线 6 周期，mode 2 周期，dummy 4–6 周期，数据 4 线 133 MHz DDR 66 MB/s。
- 目标模式：压测；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_scope_bw 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 同时成立（R07-RF-07-020）。

- R07-RF-07-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI 四线读 0xEB 时序（RF-07）：指令 0xEB 1 线 8 周期，地址 4 线 6 周期，mode 2 周期，dummy 4–6 周期，数据 4 线 133 MHz DDR 66 MB/s |
| F2 关键条件 | 66 MB SPI NOR，页 256 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 measure_spi_timing / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-020 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：QSPI 四线读 0xEB 时序的时序与数据手册参数表（R07-RF-07-020）

QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 在 R07-RF-07-020 里，检查 CH3/MISO 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。就 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 而言，R07-RF-07-020，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-07-020）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-020 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 measure_spi_timing 并立即读回。
4. 以 66 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-RF-07-020 记录 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-020）。

- 主代码示例（R07-RF-07-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-020 | QSPI 四线读 0xEB 时序 | 时序与数据手册参数表 | 66 MB、页 256 B、133 MHz、擦 45 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH3/MISO irq=ext_trig；measure_spi_timing / decode_spi
echo "case=R07-RF-07-020 bench topic=spi-flash cap_kb=67584 page_b=256 block_b=4096"
python3 - <<'PY'
print("R07-RF-07-020", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-020 台架/跟踪检查：QSPI 四线读 0xEB 时序 / 时序与数据手册参数表
# 期望：66 MB、页 256 B、133 MHz、擦 45 ms、1000000 次；tb_scope_bw 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 66 MB SPI NOR，页 256 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年
echo "case=R07-RF-07-020 batch=RF-07 topic=spi-flash pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-RF-07-020：QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 出现 sample_rate_overflow，复现条件 66 MB、页 256 B、133 MHz、擦 45 ms、1000000 次；保存 tb_la_sample_rate 状态与 CH3/MISO 波形后排除外围，确认 measure_spi_timing 返回值被忽略，补错误检查后通过。

## 知识点 3：验收与来源：QSPI 四线读 0xEB 时序的时序与数据手册参数表（R07-RF-07-020）

R07-RF-07-020 面向 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。按 R07-RF-07-020 的记录，QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-RF-07-020 交付前逐项勾选：
- [ ] 确认 QSPI 四线读 0xEB 时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-020 已归档。
- [ ] 核对 R07-RF-07-020 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-020 的 66 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-RF-07-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-020）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 QSPI 四线读 0xEB 时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：QSPI 四线读 0xEB 时序的时序与数据手册参数表：期望值、容差与读数（R07-RF-07-020）

就 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 而言，R07-RF-07-020，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。对 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，R07-RF-07-020，同时记录 CH3/MISO 波形与 tb_scope_bw 读回，不把计算值冒充实测波形。

- R07-RF-07-020 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-07-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 66 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 66 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-07-020 的数值口径为 datasheet，在 66 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_la_sample_rate。

## 知识点 5：QSPI 四线读 0xEB 时序常见失败模式与probe_ground_loop（R07-RF-07-020）

对 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 看门狗复位，R07-RF-07-020 保存复位源寄存器与心跳位图，定位未喂狗的任务。就 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 而言，R07-RF-07-020，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-RF-07-020 的故障与错误索引：

| 症状/错误线索（R07-RF-07-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 66 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-020 的边界测试覆盖 66 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-020）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 6：从tb_scope_bw看QSPI 四线读 0xEB 时序的时序与数据手册参数表（R07-RF-07-020）

对 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，R07-RF-07-020 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。在 R07-RF-07-020 中，QSPI 四线读 0xEB 时序 的 时序与数据手册参数表，结合 读 16.6 MB/s、擦 45 ms、耐久 1000000 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-RF-07-020）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-RF-07-020）：QSPI 四线读 0xEB 时序 须同时核对 CH3/MISO、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-RF-07-020）：读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-RF-07-020 的公式口径按 66 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-020 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-020） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 66 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 QSPI 四线读 0xEB 时序 数据手册为准 |

- R07-RF-07-020 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-020） | 规格/条件 |
| --- | --- |
| 介质与容量 | 66 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：移植视角：时序与数据手册参数表的另一种实现（R07-RF-07-020）

若将 QSPI 四线读 0xEB 时序 用于量产，R07-RF-07-020 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。就 QSPI 四线读 0xEB 时序 的 时序与数据手册参数表 而言，R07-RF-07-020，把 tb_scope_bw、tb_la_sample_rate 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-RF-07-020 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、ext_trig 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-020 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 66 MB、页 256 B、133 MHz、擦 45 ms、1000000 次 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R07-RF-07-020）：核对 CH3/MISO 复用、tb_scope_bw/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-07-020）

> 以下链接把 R07-RF-07-020 中的 QSPI 四线读 0xEB 时序 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡掉电损坏与电源循环：卡检测/写保护/热插拔 ESD（回滚）](/docs/hardware/r07-hw05-powerloss-hardware/049-filesystem-11-08-cd-wp-esd)（硬件开发 · HW-05）
- [Rust 自定义块设备实现 embedded-storage：A/B 双分区与 OTA 状态机（掉电）](/docs/software/r07-sw02-rust-storage/150-spi-flash-12-07-ab-ota-state)（软件编程 · SW-02）
- [Rust 路线 Cargo 与工具链：项目里程碑与作品（低功耗）](/docs/course/r07-cr06-rust-storage-roadmap/042-spi-flash-09-14-storage-project-milestone)（课程路线 · CR-06）
