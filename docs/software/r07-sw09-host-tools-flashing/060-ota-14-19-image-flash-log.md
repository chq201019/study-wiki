---
category: software
description: OpenOCD 烧录与校验的镜像制作与烧录/日志读取：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-081）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-09
- 存储文件系统OTA
- topic/ota
- ota
- platform/bench
- new
title: OpenOCD 烧录与校验：镜像制作与烧录/日志读取（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# OpenOCD 烧录与校验：镜像制作与烧录/日志读取（清单）

> 先看结论：OpenOCD 烧录与校验 做 镜像制作与烧录/日志读取 时，先量 CH2/SCK 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 tb_timebase/tb_la_sample_rate 确认配置已生效（R07-SW-09-081）。

R07-SW-09-081 索引：image-flash-log；镜像制作与烧录/日志读取；清单；OpenOCD 烧录与校验；tb_timebase；tb_la_sample_rate；export_csv；measure_spi_timing；CH2/SCK；CH3_falling；probe_ground_loop；cda0500002d8；校验 7428e96031b1ef99031cf4d7；指纹 de44a57f69f9e3cd1faa1c65。 0x7428e96031b1ef99031cf4d7 0xde44a57f69f9e3cd1faa1c65 0xcda0500002d8 0x7428e96031b1cda050。

## 知识点 1：OpenOCD 烧录与校验：清单场景下的镜像制作与烧录/日志读取结论（R07-SW-09-081）

把 OpenOCD 烧录与校验 用于 清单 场景前，R07-SW-09-081 先界定边界：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，且 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c 'program app.elf verify reset exit'，SWD 4 MHz，512 KB 写 6 s。R07-SW-09-081 将 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 tb_la_sample_rate 与 CH3_falling 的具体证据。

- 记录号：R07-SW-09-081；对象：OpenOCD 烧录与校验（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c 'program app.elf verify reset exit'，SWD 4 MHz，512 KB 写 6 s。
- 目标模式：清单；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-081）。

- R07-SW-09-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OpenOCD 烧录与校验（SW-09）：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c 'program app.elf verify reset exit'，SWD 4 MHz，512 KB 写 6 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_timebase 与 tb_la_sample_rate；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-SW-09-081 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：OpenOCD 烧录与校验的镜像制作与烧录/日志读取（R07-SW-09-081）

对 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，R07-SW-09-081，把超时设为 100 ms 并检查返回值，失败时按 probe_ground_loop 分支记录现场。R07-SW-09-081 处理 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取 时，检查 CH2/SCK 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-09-081）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-SW-09-081 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_la_sample_rate，调用 export_csv 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R07-SW-09-081 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-081）。

- 主代码示例（R07-SW-09-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-09-081 | OpenOCD 烧录与校验 | 镜像制作与烧录/日志读取 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_la_sample_rate pin=CH2/SCK irq=CH3_falling；export_csv / measure_spi_timing
echo "case=R07-SW-09-081 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-SW-09-081", "pin", "CH2/SCK", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-SW-09-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-081 台架/跟踪检查：OpenOCD 烧录与校验 / 镜像制作与烧录/日志读取
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-081 batch=SW-09 topic=ota pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-SW-09-081：清单 验证中 OpenOCD 烧录与校验 触发“probe_ground_loop”；现场先量 1.8 V 与 CH2/SCK，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH3_falling 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 3：交付前检查：OpenOCD 烧录与校验的镜像制作与烧录/日志读取（R07-SW-09-081）

R07-SW-09-081 针对 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，确认冷启动 100 次无失败，交接时同时移交测试脚本。R07-SW-09-081 面向 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-SW-09-081 交付前逐项勾选：
- [ ] 确认 OpenOCD 烧录与校验 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-SW-09-081 已归档。
- [ ] 核对 R07-SW-09-081 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_la_sample_rate，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-081 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-SW-09-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-081 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-081）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 OpenOCD 烧录与校验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：OpenOCD 烧录与校验的镜像制作与烧录/日志读取：期望值、容差与读数（R07-SW-09-081）

就 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取 而言，R07-SW-09-081，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。R07-SW-09-081 针对 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-SW-09-081 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | probe_ground_loop | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-081 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_la_sample_rate。

## 知识点 5：OpenOCD 烧录与校验的镜像制作与烧录/日志读取边界与恢复（R07-SW-09-081）

处理 OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取 故障时，R07-SW-09-081 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 OpenOCD 烧录与校验 的偶发失败，R07-SW-09-081 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-SW-09-081 的故障与错误索引：

| 症状/错误线索（R07-SW-09-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_la_sample_rate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-081 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-081）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 6：镜像制作与烧录/日志读取背后的tb_timebase与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-SW-09-081）

按 R07-SW-09-081 的记录，OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，用 CH2/SCK 电平变化解释 CH3_falling 触发，把结论写进 F6 公式行与基线表。按 R07-SW-09-081 的记录，OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取，把 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c 'program app.elf verify reset exit'，SWD 4 MHz，512 KB 写 6 s 映射到块设备接口，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-SW-09-081）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-SW-09-081）：OpenOCD 烧录与校验 须同时核对 CH2/SCK、tb_timebase 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-SW-09-081）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-09-081 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-081 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-081） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 OpenOCD 烧录与校验 数据手册为准 |

- R07-SW-09-081 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-SW-09-081） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：对照与取舍：OpenOCD 烧录与校验的镜像制作与烧录/日志读取（R07-SW-09-081）

在 R07-SW-09-081 的对照表中，OpenOCD 烧录与校验 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。OpenOCD 烧录与校验 的 镜像制作与烧录/日志读取 在 R07-SW-09-081 里，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-09-081 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-081 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R07-SW-09-081）：核对 CH2/SCK 复用、tb_timebase/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-09-081）

> 以下链接把 R07-SW-09-081 中的 OpenOCD 烧录与校验 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF5340 DK 双核存储与排针：存储故障根因与复位恢复（双分区）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-018)（硬件开发 · HW-01）
- [存储路线第 6 站双分区 OTA：存储概念与术语表](/docs/course/r07-cr04-embedded-storage-roadmap/055-ota-06-02-storage-concepts-terms)（课程路线 · CR-04）
- [STM32WL LoRa 存储与 OTA：分区表与双 Bank 启动（量产）](/docs/chips/r07-ch01-stm32-storage/043-ota-12-06-partition-dualbank-map)（芯片专栏 · CH-01）
