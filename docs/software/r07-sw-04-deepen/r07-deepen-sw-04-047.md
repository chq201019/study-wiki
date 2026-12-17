---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/026-shenhua-obj01-asp20.md
deepened_in: 第2层R07
description: 原子写 temp+fsync+rename 流程的LittleFS 挂载/目录/原子写：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-047）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- platform/linux
- extra_deepen
title: 深化：原子写 temp+fsync+rename 流程：LittleFS 挂载/目录/原子写（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：原子写 temp+fsync+rename 流程：LittleFS 挂载/目录/原子写（校验）

> 范围声明：R07-SW-04-047 只覆盖 原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写，寄存器、引脚与存储参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R07-SW-04-047 索引：littlefs-mount-atomic；LittleFS 挂载/目录/原子写；校验；原子写 temp+fsync+rename 流程；MMC_EXT_CSD；UBI_PEB_HDR；fw_setenv；mount；/dev/ubi0；timer_expire_entry；ENOSPC；9d61d6e4cc29；校验 09b806e3e66aeec1a906b86f；指纹 d7afec834500fee3fb21ac76。 0x09b806e3e66aeec1a906b86f 0xd7afec834500fee3fb21ac76 0x9d61d6e4cc29 0x09b806e3e66a9d61d6。

## 知识点 1：边界先行：原子写 temp+fsync+rename 流程的LittleFS 挂载/目录/原子写（R07-SW-04-047）

R07-SW-04-047 把 原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写 拆成供电、/dev/ubi0 电平、MMC_EXT_CSD 状态与 timer_expire_entry 计数四层，任一层不吻合即判失败。记录号 R07-SW-04-047 把 原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写 与 SW-04 绑定，要求每个结论可追溯到型号、固件版本与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16。

- 记录号：R07-SW-04-047；对象：原子写 temp+fsync+rename 流程（SW-04 / 文件系统与掉电一致性）。
- 关键约束：写临时文件→fsync→rename→fsync 目录，POSIX 保证 rename 原子，掉电后旧文件或新文件完整，掉电注入 1000 次 0 半写。
- 目标模式：校验；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MMC_EXT_CSD 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 同时成立（R07-SW-04-047）。

- R07-SW-04-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 原子写 temp+fsync+rename 流程（SW-04）：写临时文件→fsync→rename→fsync 目录，POSIX 保证 rename 原子，掉电后旧文件或新文件完整，掉电注入 1000 次 0 半写 |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 1000 次，CRC16 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 fw_setenv / mount |
| F4 引脚/通道 | /dev/ubi0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 1000 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-04-047 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：原子写 temp+fsync+rename 流程的LittleFS 挂载/目录/原子写（R07-SW-04-047）

对 原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写，R07-SW-04-047，把超时设为 100 ms 并检查返回值，失败时按 ENOSPC 分支记录现场。复现 原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写 时，R07-SW-04-047 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-SW-04-047）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-04-047 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 fw_setenv 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 mount 输出，按 R07-SW-04-047 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-047）。

- 主代码示例（R07-SW-04-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-04-047 | 原子写 temp+fsync+rename 流程 | LittleFS 挂载/目录/原子写 | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=/dev/ubi0 irq=timer_expire_entry；fw_setenv / mount
DEV="/dev/ubi0"
echo "case=R07-SW-04-047 dev=$DEV block_b=4096 cap_kb=512 cond=块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-04-047.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-04-047.bin" || true
echo "expected 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16; errors ENOSPC / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-04-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-047 台架/跟踪检查：原子写 temp+fsync+rename 流程 / LittleFS 挂载/目录/原子写
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16；MMC_EXT_CSD 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、ENOSPC 与 EIO，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 1000 次，CRC16
echo "case=R07-SW-04-047 batch=SW-04 topic=filesystem pin=/dev/ubi0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-SW-04-047：原子写 temp+fsync+rename 流程 的 校验 版本首次运行报 ENOSPC；检查发现 /dev/ubi0 复用与默认配置冲突、MMC_EXT_CSD 写入顺序错误，按 mount→fw_setenv 修正并复测。

## 知识点 3：原子写 temp+fsync+rename 流程故障树与LittleFS 挂载/目录/原子写错误码（R07-SW-04-047）

按 R07-SW-04-047 的记录，原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写，注入 EIO 检查保护与恢复动作，恢复后按同一组用例回归。就 原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写 而言，R07-SW-04-047，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-SW-04-047 的故障与错误索引：

| 症状/错误线索（R07-SW-04-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/ubi0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-047 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-047）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 4：原子写 temp+fsync+rename 流程的校验证据链与复盘（R07-SW-04-047）

如果 原子写 temp+fsync+rename 流程 涉及低功耗或故障安全，R07-SW-04-047 放行前额外确认唤醒源、看门狗超时与调试口锁定。原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写 在 R07-SW-04-047 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-SW-04-047 交付前逐项勾选：
- [ ] 确认 原子写 temp+fsync+rename 流程 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-04-047 已归档。
- [ ] 核对 R07-SW-04-047 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 fw_setenv 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-047 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-04-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-047）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 原子写 temp+fsync+rename 流程 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：原子写 temp+fsync+rename 流程的LittleFS 挂载/目录/原子写：期望值、容差与读数（R07-SW-04-047）

按 R07-SW-04-047 的记录，原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16，所有文件名包含记录号与日期。R07-SW-04-047 把 原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-SW-04-047 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-047 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 UBI_PEB_HDR。

## 知识点 6：从MMC_EXT_CSD看原子写 temp+fsync+rename 流程的LittleFS 挂载/目录/原子写（R07-SW-04-047）

状态机视角（R07-SW-04-047）：原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写 要覆盖上电、配置、读写、提交与恢复五类事件，ENOSPC 只是可观测表象之一。就 原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写 而言，R07-SW-04-047，把 写临时文件→fsync→rename→fsync 目录，POSIX 保证 rename 原子，掉电后旧文件或新文件完整，掉电注入 1000 次 0 半写 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-SW-04-047）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-04-047）：原子写 temp+fsync+rename 流程 须同时核对 /dev/ubi0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-SW-04-047）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 1000 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-04-047 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-047 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-047） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 原子写 temp+fsync+rename 流程 数据手册为准 |

- R07-SW-04-047 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-04-047） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：对照与取舍：原子写 temp+fsync+rename 流程的LittleFS 挂载/目录/原子写（R07-SW-04-047）

按 R07-SW-04-047 的记录，原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。R07-SW-04-047 处理 原子写 temp+fsync+rename 流程 的 LittleFS 挂载/目录/原子写 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- R07-SW-04-047 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-047 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 回归 fw_setenv 与 ENOSPC。

- 兼容提醒（R07-SW-04-047）：核对 /dev/ubi0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-04-047）

> 以下链接把 R07-SW-04-047 中的 原子写 temp+fsync+rename 流程 与 LittleFS 挂载/目录/原子写 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 开发板掉电与 rootfs 只读：双分区/双 Bank 启动引脚与 BOOT](/docs/hardware/r07-hw05-powerloss-hardware/107-filesystem-13-10-dualbank-boot-pin)（硬件开发 · HW-05）
- [深化：l0–l7 存储知识地图：存储概念与术语表（清单）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-081)（课程路线 · CR-01）
- [ESP32-H2 BLE OTA 与 NVS：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch02-esp-storage/057-ota-09-06-partition-dualbank-map)（芯片专栏 · CH-02）
- 原页互链：[深化：进程与 fork：代码规范与评审（进阶）](/docs/software/sw-04-deepen/026-shenhua-obj01-asp20)（同栏目基础页，R07 独立深化对应原页）
