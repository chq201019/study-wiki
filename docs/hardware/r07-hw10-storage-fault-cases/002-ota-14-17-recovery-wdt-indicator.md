---
category: hardware
description: OTA 校验失败 SHA 不匹配的恢复按键/状态指示/看门狗配合：面向 HW-10 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-019）。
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
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/bench
- new
title: OTA 校验失败 SHA 不匹配：恢复按键/状态指示/看门狗配合（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# OTA 校验失败 SHA 不匹配：恢复按键/状态指示/看门狗配合（量产）

> 核心结论：OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合 必须同时核对 CH1/CS 波形、tb_la_sample_rate 读回与 tb_current_range 状态（R07-HW-10-019），缺一不可。

R07-HW-10-019 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；量产；OTA 校验失败 SHA 不匹配；tb_la_sample_rate；tb_current_range；decode_spi；capture_power_loss；CH1/CS；CH3_falling；sample_rate_overflow；d18a8cc05f9a；校验 32bed459cb056717664f37a8；指纹 206635ccc39394ab6c3af16c。 0x32bed459cb056717664f37a8 0x206635ccc39394ab6c3af16c 0xd18a8cc05f9a 0x32bed459cb05d18a8c。

## 知识点 1：恢复按键/状态指示/看门狗配合落点：OTA 校验失败 SHA 不匹配判定口径（R07-HW-10-019）

就 OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-10-019，把 恢复按键/状态指示/看门狗配合 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。对 OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合，R07-HW-10-019 先把 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-HW-10-019；对象：OTA 校验失败 SHA 不匹配（HW-10 / 分区表、Bootloader 与 OTA）。
- 关键约束：升级包签名后追加 4 B 长度导致 hash 变化，bootloader 校验失败拒绝启动，签名区与镜像区分离后校验通过。
- 目标模式：量产；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_la_sample_rate 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-10-019）。

- R07-HW-10-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OTA 校验失败 SHA 不匹配（HW-10）：升级包签名后追加 4 B 长度导致 hash 变化，bootloader 校验失败拒绝启动，签名区与镜像区分离后校验通过 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 decode_spi / capture_power_loss |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-019 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：OTA 校验失败 SHA 不匹配的恢复按键/状态指示/看门狗配合（R07-HW-10-019）

对 OTA 校验失败 SHA 不匹配 的读写测试，R07-HW-10-019 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R07-HW-10-019 中，OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合，同时记录 CH1/CS 波形与 tb_la_sample_rate 读回，所有文件名包含记录号与日期。

- R07-HW-10-019 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-10-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | sample_rate_overflow | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-10-019 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_current_range。

## 知识点 3：恢复按键/状态指示/看门狗配合背后的tb_la_sample_rate与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-HW-10-019）

OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合 在 R07-HW-10-019 里，把 升级包签名后追加 4 B 长度导致 hash 变化，bootloader 校验失败拒绝启动，签名区与镜像区分离后校验通过 映射到块设备接口，避免把典型值当作保证值。R07-HW-10-019 针对 OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-HW-10-019）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-019）：OTA 校验失败 SHA 不匹配 须同时核对 CH1/CS、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-10-019）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-10-019 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-10-019 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-019） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 OTA 校验失败 SHA 不匹配 数据手册为准 |

- R07-HW-10-019 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-019） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：验收与来源：OTA 校验失败 SHA 不匹配的恢复按键/状态指示/看门狗配合（R07-HW-10-019）

R07-HW-10-019 面向 OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合，确认冷启动 100 次无失败，维护窗口复核上游发布说明。R07-HW-10-019 处理 OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-HW-10-019 交付前逐项勾选：
- [ ] 确认 OTA 校验失败 SHA 不匹配 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-019 已归档。
- [ ] 核对 R07-HW-10-019 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 decode_spi 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-019 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-10-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-019）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 OTA 校验失败 SHA 不匹配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：恢复按键/状态指示/看门狗配合与tb_current_range（R07-HW-10-019）

R07-HW-10-019 面向 OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合，先查 tb_current_range 状态位与 sample_rate_overflow 的触发条件，必要时降低频率或延长超时定位。在 R07-HW-10-019 的排错记录里，OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-HW-10-019 的故障与错误索引：

| 症状/错误线索（R07-HW-10-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-019 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-019）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 6：OTA 校验失败 SHA 不匹配接线、配置与代码（R07-HW-10-019）

R07-HW-10-019 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 版本、目标型号与接线图，避免地址或分区误用。按 R07-HW-10-019 的记录，OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 tb_la_sample_rate 与 tb_current_range，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-10-019）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-019 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 decode_spi 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 capture_power_loss 输出，按 R07-HW-10-019 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-019）。

- 主代码示例（R07-HW-10-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-019 | OTA 校验失败 SHA 不匹配 | 恢复按键/状态指示/看门狗配合 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH1/CS irq=CH3_falling；decode_spi / capture_power_loss
echo "case=R07-HW-10-019 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-HW-10-019", "pin", "CH1/CS", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-019 台架/跟踪检查：OTA 校验失败 SHA 不匹配 / 恢复按键/状态指示/看门狗配合
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_la_sample_rate 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-10-019 batch=HW-10 topic=ota pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-10-019：OTA 校验失败 SHA 不匹配 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_current_range 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：OTA 校验失败 SHA 不匹配的量产版本差异与兼容（R07-HW-10-019）

按 R07-HW-10-019 的记录，OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。OTA 校验失败 SHA 不匹配 的 恢复按键/状态指示/看门狗配合 在 R07-HW-10-019 里，检查 decode_spi 与 capture_power_loss 的超时单位与返回码，避免只凭典型值做选型结论。

- R07-HW-10-019 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-019 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 decode_spi 与 sample_rate_overflow。

- 兼容提醒（R07-HW-10-019）：核对 CH1/CS 复用、tb_la_sample_rate/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-10-019）

> 以下链接把 R07-HW-10-019 中的 OTA 校验失败 SHA 不匹配 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ftrace 跟踪文件系统延迟：FATFS/SPIFFS 配置与兼容（低功耗）](/docs/software/r07-sw07-storage-test-debug-perf/085-filesystem-08-05-fatfs-spiffs-config)（软件编程 · SW-07）
- [能力验收项目与答辩：存储概念与术语表（回滚）](/docs/course/r07-cr10-production-interview/060-ota-12-02-storage-concepts-terms)（课程路线 · CR-10）
- [nRF52 Zephyr NVS 与设置：擦写时间与性能基线（校验）](/docs/chips/r07-ch04-nrf-storage/005-eeprom-10-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
