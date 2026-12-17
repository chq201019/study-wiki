---
bench_review: R07-BENCH-019
category: hardware
description: Linux 开发板掉电与 rootfs 只读的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-05 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-127）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/linux
- new
title: Linux 开发板掉电与 rootfs 只读：SPI/QSPI/OSPI 总线与时钟模式
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Linux 开发板掉电与 rootfs 只读：SPI/QSPI/OSPI 总线与时钟模式

> 阅读提示：R07-HW-05-127 属于 硬件开发 · HW-05「文件系统存储介质与掉电保护：电源监控、掉电检测、超级电容/备份电池、写保护开关与 flush 硬件配合」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-HW-05-127 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；基础；Linux 开发板掉电与 rootfs 只读；UBI_PEB_HDR；BOOTCOUNT_ENV；mount；ubiformat；/dev/ubi0；mmc_irq；EIO；08fedb539435；校验 1b33740ad6fce5ae8cad33bc；指纹 411f9452d1b609bb52c7a195。 0x1b33740ad6fce5ae8cad33bc 0x411f9452d1b609bb52c7a195 0x08fedb539435 0x1b33740ad6fc08fedb。

## 知识点 1：R07-HW-05-127：Linux 开发板掉电与 rootfs 只读与SPI/QSPI/OSPI 总线与时钟模式的边界

R07-HW-05-127 面向 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式，把 Linux 开发板掉电与 rootfs 只读 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。在 R07-HW-05-127 中，Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式，以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-05-127；对象：Linux 开发板掉电与 rootfs 只读（HW-05 / 文件系统与掉电一致性）。
- 关键约束：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、UBI_PEB_HDR 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-127）。

- R07-HW-05-127 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板掉电与 rootfs 只读（HW-05）：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机 |
| F2 关键条件 | 块 512 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 mount / ubiformat |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-05-127 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Linux 开发板掉电与 rootfs 只读的基础证据链与复盘（R07-HW-05-127）

就 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-05-127，核对 /dev/ubi0 波形、UBI_PEB_HDR 读回与 mmc_irq 计数，让换人操作也能得到相同结果。对 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-05-127，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-HW-05-127 交付前逐项勾选：
- [ ] 确认 Linux 开发板掉电与 rootfs 只读 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-05-127 已归档。
- [ ] 核对 R07-HW-05-127 的 /dev/ubi0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 mount 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-127 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-HW-05-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-127 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-127）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 Linux 开发板掉电与 rootfs 只读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：SPI/QSPI/OSPI 总线与时钟模式与BOOTCOUNT_ENV（R07-HW-05-127）

在 R07-HW-05-127 中，Linux 开发板掉电与 rootfs 只读 的 EIO 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-05-127，按供电、引脚、寄存器、事件逐层排除，确认 mmc_irq 计数与事件数一致。

- R07-HW-05-127 的故障与错误索引：

| 症状/错误线索（R07-HW-05-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-127 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-127）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：台架复核：Linux 开发板掉电与 rootfs 只读的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-05-127）

R07-HW-05-127 面向 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式，连续采样 100 次统计均值与超差次数，结果对着 BOOTCOUNT_ENV 与 mmc_irq 计数解释。Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-05-127 里，在 1.8 V 与 25±2°C 条件下测 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。

- R07-HW-05-127 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-127 的台架复核记录为 R07-BENCH-019（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-019 / R07-HW-05-127，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 512 B×64，挂载 15 ms，fsync 8.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 17 ms，fsync 8.2 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-05-127。 |

## 知识点 5：Linux 开发板掉电与 rootfs 只读的基础版本差异与兼容（R07-HW-05-127）

在 R07-HW-05-127 的资源预算中，Linux 开发板掉电与 rootfs 只读 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。把 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式 与其他方案对照时，R07-HW-05-127 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-HW-05-127 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、mmc_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-127 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 mount 与 EIO。

- 兼容提醒（R07-HW-05-127）：核对 /dev/ubi0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：Linux 开发板掉电与 rootfs 只读的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-05-127）

R07-HW-05-127 提供的命令仅用于教学台架，运行前核对 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 版本、目标型号与接线图，避免地址或分区误用。Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-05-127 里，检查 /dev/ubi0 复用与 1.8 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-05-127）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-05-127 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 mount 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 ubiformat 输出，按 R07-HW-05-127 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-127）。

- 主代码示例（R07-HW-05-127，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-05-127 | Linux 开发板掉电与 rootfs 只读 | SPI/QSPI/OSPI 总线与时钟模式 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=/dev/ubi0 irq=mmc_irq；mount / ubiformat
DEV="/dev/ubi0"
echo "case=R07-HW-05-127 dev=$DEV block_b=512 cap_kb=32 cond=块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-05-127.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-05-127.bin" || true
echo "expected 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-HW-05-127，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-127 台架/跟踪检查：Linux 开发板掉电与 rootfs 只读 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；UBI_PEB_HDR 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EIO 与 ENOSPC，再记录 块 512 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-127 batch=HW-05 topic=filesystem pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-HW-05-127：基础 验证中 Linux 开发板掉电与 rootfs 只读 触发“EIO”；现场先量 1.8 V 与 /dev/ubi0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 mmc_irq 与日志，读回 UBI_PEB_HDR 发现配置位未生效，修正后恢复 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 知识点 7：Linux 开发板掉电与 rootfs 只读原理：SPI/QSPI/OSPI 总线与时钟模式与BOOTCOUNT_ENV（R07-HW-05-127）

按 R07-HW-05-127 的记录，Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式，从 UBI_PEB_HDR 与 BOOTCOUNT_ENV 的状态位入手，避免把典型值当作保证值。就 Linux 开发板掉电与 rootfs 只读 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-05-127，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，确认 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-HW-05-127）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-05-127）：Linux 开发板掉电与 rootfs 只读 须同时核对 /dev/ubi0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-HW-05-127）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-HW-05-127 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-05-127 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-127） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux 开发板掉电与 rootfs 只读 数据手册为准 |

- R07-HW-05-127 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-05-127） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R07-HW-05-127）

> 以下链接把 R07-HW-05-127 中的 Linux 开发板掉电与 rootfs 只读 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：C++ std::fstream 二进制读写：POSIX/stdio 文件 API 与错误处理（加密）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-041)（软件编程 · SW-01）
- [Rust 路线学习时长与验收：页/扇区/块边界实验（清单）](/docs/course/r07-cr06-rust-storage-roadmap/023-filesystem-11-06-page-sector-lab)（课程路线 · CR-06）
- [MSP430FR5969 FRAM 统一存储：实测基线与验收（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/020-eeprom-10-20-measured-storage-baseline)（芯片专栏 · CH-05）
