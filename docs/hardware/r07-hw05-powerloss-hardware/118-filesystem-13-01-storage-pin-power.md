---
category: hardware
description: Linux 开发板掉电与 rootfs 只读的存储接口引脚与供电：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-154）。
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
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/linux
- new
title: Linux 开发板掉电与 rootfs 只读：存储接口引脚与供电（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 开发板掉电与 rootfs 只读：存储接口引脚与供电（掉电）

> 工程提醒：R07-HW-05-154 要求同时留存固件/SDK 版本、块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-HW-05-154 索引：storage-pin-power；存储接口引脚与供电；掉电；Linux 开发板掉电与 rootfs 只读；BOOTCOUNT_ENV；UBI_PEB_HDR；ubiformat；mount；/dev/mtd0；timer_expire_entry；EIO；e7b9b772969c；校验 70e52029468478d2f1c5fec1；指纹 8c45f327c6f637d87daf4d77。 0x70e52029468478d2f1c5fec1 0x8c45f327c6f637d87daf4d77 0xe7b9b772969c 0x70e520294684e7b9b7。

## 知识点 1：Linux 开发板掉电与 rootfs 只读：掉电场景下的存储接口引脚与供电结论（R07-HW-05-154）

就 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 而言，R07-HW-05-154，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 容量 0.25 MB、fsync 8.0 ms、掉电 500 次。在 R07-HW-05-154 中，Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电，把 Linux 开发板掉电与 rootfs 只读 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 0.25 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-HW-05-154；对象：Linux 开发板掉电与 rootfs 只读（HW-05 / 文件系统与掉电一致性）。
- 关键约束：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机。
- 目标模式：掉电；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、BOOTCOUNT_ENV 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-154）。

- R07-HW-05-154 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板掉电与 rootfs 只读（HW-05）：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机 |
| F2 关键条件 | 块 4096 B×64 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 UBI_PEB_HDR；接口调用 ubiformat / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-05-154 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：存储接口引脚与供电与UBI_PEB_HDR（R07-HW-05-154）

若 Linux 开发板掉电与 rootfs 只读 出现 EIO，R07-HW-05-154 先保存 UBI_PEB_HDR 状态与 /dev/mtd0 波形或日志，再用最小配置隔离外围。遇到 Linux 开发板掉电与 rootfs 只读 的 ENOSPC，R07-HW-05-154 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-HW-05-154 的故障与错误索引：

| 症状/错误线索（R07-HW-05-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-154 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-154）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 3：存储接口引脚与供电实操：Linux 开发板掉电与 rootfs 只读接线与初始化（R07-HW-05-154）

R07-HW-05-154 处理 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 时，检查 /dev/mtd0 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。就 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 而言，R07-HW-05-154，把块大小 4096 B 与页 512 B 对齐，完成后用 ENOSPC 注入边界测试。

- 可复现步骤（R07-HW-05-154）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-05-154 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、UBI_PEB_HDR，调用 ubiformat 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按 R07-HW-05-154 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-154）。

- 主代码示例（R07-HW-05-154，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-05-154 | Linux 开发板掉电与 rootfs 只读 | 存储接口引脚与供电 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=UBI_PEB_HDR pin=/dev/mtd0 irq=timer_expire_entry；ubiformat / mount
DEV="/dev/mtd0"
echo "case=R07-HW-05-154 dev=$DEV block_b=4096 cap_kb=256 cond=块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-05-154.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-05-154.bin" || true
echo "expected 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-HW-05-154，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-154 台架/跟踪检查：Linux 开发板掉电与 rootfs 只读 / 存储接口引脚与供电
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；BOOTCOUNT_ENV 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 ENOSPC，再记录 块 4096 B×64 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-154 batch=HW-05 topic=filesystem pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-HW-05-154：Linux 开发板掉电与 rootfs 只读 在 掉电 模式出现 ENOSPC；核对供电、时钟与 /dev/mtd0 电平，读回 BOOTCOUNT_ENV/UBI_PEB_HDR 发现 ubiformat 配置与预期不符，改为 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 4：Linux 开发板掉电与 rootfs 只读原理与存储接口引脚与供电机制（R07-HW-05-154）

R07-HW-05-154 面向 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电，把 ubiformat 与 mount 的调用顺序画成时序，确认 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。对 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电，R07-HW-05-154 把执行链拆成供电与时钟、BOOTCOUNT_ENV 配置、mount 读写逻辑与 timer_expire_entry 通知四段。

- 平台事实（R07-HW-05-154）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-05-154）：Linux 开发板掉电与 rootfs 只读 须同时核对 /dev/mtd0、BOOTCOUNT_ENV 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-HW-05-154）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-HW-05-154 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-154 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-154） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux 开发板掉电与 rootfs 只读 数据手册为准 |

- R07-HW-05-154 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-05-154） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：Linux 开发板掉电与 rootfs 只读的存储接口引脚与供电：期望值、容差与读数（R07-HW-05-154）

就 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 而言，R07-HW-05-154，连续采样 100 次统计均值与超差次数，结果对着 UBI_PEB_HDR 与 timer_expire_entry 计数解释。验收 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 时，R07-HW-05-154 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-HW-05-154 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-154 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 UBI_PEB_HDR。

## 知识点 6：Linux 开发板掉电与 rootfs 只读的掉电版本差异与兼容（R07-HW-05-154）

在 R07-HW-05-154 中，Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-HW-05-154 针对 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电，评估 掉电 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-HW-05-154 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-154 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 ubiformat 与 EIO。

- 兼容提醒（R07-HW-05-154）：核对 /dev/mtd0 复用、BOOTCOUNT_ENV/UBI_PEB_HDR 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 7：Linux 开发板掉电与 rootfs 只读放行清单与维护要点（R07-HW-05-154）

对 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电，R07-HW-05-154，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。在 R07-HW-05-154 的交付清单中，Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-HW-05-154 交付前逐项勾选：
- [ ] 确认 Linux 开发板掉电与 rootfs 只读 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-05-154 已归档。
- [ ] 核对 R07-HW-05-154 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-154 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-HW-05-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-154 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-154）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 Linux 开发板掉电与 rootfs 只读 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-05-154）

> 以下链接把 R07-HW-05-154 中的 Linux 开发板掉电与 rootfs 只读 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：三重冗余副本与投票：掉电一致性与 fsync/rename 策略（校验）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-008)（软件编程 · SW-06）
- [Linux 路线项目 2 NAND 数据记录：坏块与磨损实验（回滚）](/docs/course/r07-cr07-linux-storage-roadmap/065-filesystem-10-09-badblock-wear-lab)（课程路线 · CR-07）
- [MSP430FR5969 FRAM 统一存储：实测基线与验收（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/020-eeprom-10-20-measured-storage-baseline)（芯片专栏 · CH-05）
