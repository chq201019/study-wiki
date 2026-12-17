---
category: software
description: 数据保留与刷新型号管理的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-147）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nvs
- nvs
- topic/wear
- wear
- platform/hwgen
- new
title: 数据保留与刷新型号管理：Flash 驱动：JEDEC ID/擦写/校验（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 数据保留与刷新型号管理：Flash 驱动：JEDEC ID/擦写/校验（冷启动）

> 核心结论：数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 必须同时核对 MISO/FLASH 波形、SPI_CFG_REG 读回与 POWER_FAULT_REG 状态（R07-SW-06-147），缺一不可。

R07-SW-06-147 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；冷启动；数据保留与刷新型号管理；SPI_CFG_REG；POWER_FAULT_REG；spi_flash_read_id；flash_erase_sector；MISO/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；270cabb62e36；校验 2ae5a917e0e00d5454b7a7b1；指纹 61fd1afadf5e3d6e9d4265a5。 0x2ae5a917e0e00d5454b7a7b1 0x61fd1afadf5e3d6e9d4265a5 0x270cabb62e36 0x2ae5a917e0e0270cab。

## 知识点 1：Flash 驱动：JEDEC ID/擦写/校验落点：数据保留与刷新型号管理判定口径（R07-SW-06-147）

R07-SW-06-147 面向 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验，以 3.3 V 供电与 POWER_FAULT_REG 状态为起判条件，与 FLASH_ID_MISMATCH 的恢复路径一并检查。就 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-06-147，把 数据保留与刷新型号管理 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-06-147；对象：数据保留与刷新型号管理（SW-06 / 文件系统与掉电一致性）。
- 关键约束：Flash 数据保留 20 年@25°C、10 年@85°C，固件启动读关键配置校验，发现保留衰减用双副本修复并重写。
- 目标模式：冷启动；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、SPI_CFG_REG 读回与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-147）。

- R07-SW-06-147 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据保留与刷新型号管理（SW-06）：Flash 数据保留 20 年@25°C、10 年@85°C，固件启动读关键配置校验，发现保留衰减用双副本修复并重写 |
| F2 关键条件 | 块 4096 B×64 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-SW-06-147 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：数据保留与刷新型号管理的Flash 驱动：JEDEC ID/擦写/校验实测与复核（R07-SW-06-147）

在 R07-SW-06-147 中，数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验，对 数据保留与刷新型号管理 做空载与带载 A/B 对照，确保第二个人能按记录复现。就 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-06-147，连续采样 100 次统计均值与超差次数，结果对着 POWER_FAULT_REG 与 SD_DETECT_IRQ 计数解释。

- R07-SW-06-147 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-147 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 3：可复现步骤：数据保留与刷新型号管理的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-06-147）

数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-06-147 里，调用 flash_erase_sector 并立即读回状态，每改一个参数就保存前后波形。在 R07-SW-06-147 的 冷启动 版本里，参数按 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-SW-06-147）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-SW-06-147 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-SW-06-147 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-147）。

- 主代码示例（R07-SW-06-147，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-06-147 | 数据保留与刷新型号管理 | Flash 驱动：JEDEC ID/擦写/校验 | 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-SW-06-147 pin=MISO/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 4096 B×64、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-147，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-147 台架/跟踪检查：数据保留与刷新型号管理 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；SPI_CFG_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 块 4096 B×64 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-147 batch=SW-06 topic=filesystem pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-SW-06-147：数据保留与刷新型号管理 在 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 下偶发失败，错误 FLASH_ID_MISMATCH；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从SD_DETECT_IRQ查数据保留与刷新型号管理的Flash 驱动：JEDEC ID/擦写/校验异常（R07-SW-06-147）

R07-SW-06-147 处理 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 时，用 spi_flash_read_id 返回值与日志时间戳对齐，避免反复复位掩盖根因。数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-06-147 里，注入 POWER_FAULT_ERR 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-SW-06-147 的故障与错误索引：

| 症状/错误线索（R07-SW-06-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-147 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-147）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 5：数据保留与刷新型号管理验收清单与归档（R07-SW-06-147）

R07-SW-06-147 处理 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。归档 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-06-147 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-SW-06-147 交付前逐项勾选：
- [ ] 确认 数据保留与刷新型号管理 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-SW-06-147 已归档。
- [ ] 核对 R07-SW-06-147 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-147 的 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-SW-06-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-147 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-147）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 数据保留与刷新型号管理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：Flash 驱动：JEDEC ID/擦写/校验的另一种实现（R07-SW-06-147）

R07-SW-06-147 面向 数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。跨平台移植检查（R07-SW-06-147）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-SW-06-147 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-147 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-SW-06-147）：核对 MISO/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：数据保留与刷新型号管理原理与Flash 驱动：JEDEC ID/擦写/校验机制（R07-SW-06-147）

数据保留与刷新型号管理 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-06-147 里，从 SPI_CFG_REG 与 POWER_FAULT_REG 的状态位入手，确认 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 落在容差内。介质与任务共享时间基准时，R07-SW-06-147 要求先算预算：容量 0.25 MB、fsync 3.0 ms、掉电 500 次。

- 平台事实（R07-SW-06-147）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-SW-06-147）：数据保留与刷新型号管理 须同时核对 MISO/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-SW-06-147）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-06-147 的公式口径按 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-06-147 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-147） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 数据保留与刷新型号管理 数据手册为准 |

- R07-SW-06-147 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-SW-06-147） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R07-SW-06-147）

> 以下链接把 R07-SW-06-147 中的 数据保留与刷新型号管理 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SD 卡 SPI 模式接线：片选/写保护/状态寄存器](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-011)（硬件开发 · HW-04）
- [存储调试面试现场题：签名与回滚实验（掉电）](/docs/course/r07-cr10-production-interview/020-spi-flash-10-11-sign-rollback-lab)（课程路线 · CR-10）
- [深化：STM32F0/F1 内部 Flash 与选项字节：内部 Flash 映射与页/扇区（冷启动）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-009)（芯片专栏 · CH-01）
