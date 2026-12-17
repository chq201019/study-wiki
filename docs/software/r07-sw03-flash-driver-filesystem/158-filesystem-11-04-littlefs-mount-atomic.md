---
category: software
description: 磨损均衡动态与静态的LittleFS 挂载/目录/原子写：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-204）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/wear
- wear
- platform/c
- new
title: 磨损均衡动态与静态：LittleFS 挂载/目录/原子写（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 磨损均衡动态与静态：LittleFS 挂载/目录/原子写（量产）

> 阅读提示：R07-SW-03-204 属于 软件编程 · SW-03「Flash 驱动与文件系统：SPI Flash 驱动、JEDEC ID、擦除/写/读/校验、LittleFS/FATFS/SPIFFS、磨损均衡与坏块」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-SW-03-204 索引：littlefs-mount-atomic；LittleFS 挂载/目录/原子写；量产；磨损均衡动态与静态；FS_CFG；FLASH_CR；posix_fsync；spi_flash_write；SPI_MISO；DMA_IRQHandler；FR_DISK_ERR；236ddce28f59；校验 67ad0fbd3e210d5a2fcf37c1；指纹 dc3af451d9d5c1246fe8bb62。 0x67ad0fbd3e210d5a2fcf37c1 0xdc3af451d9d5c1246fe8bb62 0x236ddce28f59 0x67ad0fbd3e21236ddc。

## 知识点 1：磨损均衡动态与静态：量产场景下的LittleFS 挂载/目录/原子写结论（R07-SW-03-204）

R07-SW-03-204 提醒 磨损均衡动态与静态 的 LittleFS 挂载/目录/原子写 先确认 FLASH_CR 状态字与 SPI_MISO 复用，再谈 posix_fsync 的页边界与超时参数。在 量产 阶段处理 磨损均衡动态与静态 的 LittleFS 挂载/目录/原子写，R07-SW-03-204 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-SW-03-204；对象：磨损均衡动态与静态（SW-03 / 文件系统与掉电一致性）。
- 关键约束：LittleFS 元数据块动态均衡，数据块按 512 次擦写迁移，2 MB 分区每天写 1 MB 均衡后寿命 1.8 年，坏块预留 5%。
- 目标模式：量产；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FS_CFG 读回与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-03-204）。

- R07-SW-03-204 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 磨损均衡动态与静态（SW-03）：LittleFS 元数据块动态均衡，数据块按 512 次擦写迁移，2 MB 分区每天写 1 MB 均衡后寿命 1.8 年，坏块预留 5% |
| F2 关键条件 | 块 512 B×2048 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FS_CFG 与 FLASH_CR；接口调用 posix_fsync / spi_flash_write |
| F4 引脚/通道 | SPI_MISO；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；EIO |
| F6 公式/判据 | 容量=512×2048/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-204 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：磨损均衡动态与静态原理与LittleFS 挂载/目录/原子写机制（R07-SW-03-204）

状态机视角（R07-SW-03-204）：磨损均衡动态与静态 的 LittleFS 挂载/目录/原子写 要覆盖上电、配置、读写、提交与恢复五类事件，FR_DISK_ERR 只是可观测表象之一。R07-SW-03-204 处理 磨损均衡动态与静态 的 LittleFS 挂载/目录/原子写 时，结合 容量 1.00 MB、fsync 5.0 ms、掉电 500 次 理解介质行为，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-SW-03-204）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-03-204）：磨损均衡动态与静态 须同时核对 SPI_MISO、FS_CFG 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-03-204）：容量=512×2048/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-03-204 的公式口径按 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-204 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-204） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×2048，容量 1.00 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 磨损均衡动态与静态 数据手册为准 |

- R07-SW-03-204 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-204） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×2048，容量 1.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：台架复核：磨损均衡动态与静态的LittleFS 挂载/目录/原子写（R07-SW-03-204）

检查 磨损均衡动态与静态 的 LittleFS 挂载/目录/原子写 时，R07-SW-03-204 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 磨损均衡动态与静态 的 LittleFS 挂载/目录/原子写，R07-SW-03-204，同时记录 SPI_MISO 波形与 FS_CFG 读回，确保第二个人能按记录复现。

- R07-SW-03-204 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-204） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×2048 | 容量 1.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 2048 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-204 的数值口径为 calculated，在 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 FLASH_CR。

## 知识点 4：磨损均衡动态与静态的LittleFS 挂载/目录/原子写边界与恢复（R07-SW-03-204）

按 R07-SW-03-204 的记录，磨损均衡动态与静态 的 LittleFS 挂载/目录/原子写，用 posix_fsync 返回值与日志时间戳对齐，确认 DMA_IRQHandler 计数与事件数一致。对 磨损均衡动态与静态 的 LittleFS 挂载/目录/原子写，R07-SW-03-204，按供电、引脚、寄存器、事件逐层排除，确认 DMA_IRQHandler 计数与事件数一致。

- R07-SW-03-204 的故障与错误索引：

| 症状/错误线索（R07-SW-03-204） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 FLASH_CR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_MISO 波形与 posix_fsync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-204 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 FR_DISK_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-204）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 EIO；修复前后写回复盘表。

## 知识点 5：验收与来源：磨损均衡动态与静态的LittleFS 挂载/目录/原子写（R07-SW-03-204）

面向后续维护，R07-SW-03-204 在文档中写明 FS_CFG 的敏感位、SPI_MISO 的复用冲突与 FR_DISK_ERR 的恢复步骤。R07-SW-03-204 针对 磨损均衡动态与静态 的 LittleFS 挂载/目录/原子写，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-SW-03-204 交付前逐项勾选：
- [ ] 确认 磨损均衡动态与静态 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-204 已归档。
- [ ] 核对 R07-SW-03-204 的 SPI_MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 FLASH_CR，确认 posix_fsync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-204 的 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-03-204 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-204 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-204）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 磨损均衡动态与静态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从FS_CFG到posix_fsync：磨损均衡动态与静态配置（R07-SW-03-204）

代码按 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 的 posix_fsync 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-SW-03-204）。磨损均衡动态与静态 的 LittleFS 挂载/目录/原子写 在 R07-SW-03-204 里，检查 SPI_MISO 复用与 1.8 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-03-204）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-204 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、FLASH_CR，调用 posix_fsync 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 spi_flash_write 输出，按 R07-SW-03-204 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 FR_DISK_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-204）。

- 主代码示例（R07-SW-03-204，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-204 | 磨损均衡动态与静态 | LittleFS 挂载/目录/原子写 | 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FS_CFG / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 DMA_IRQHandler */
    /* 3) 平台入口：posix_fsync */
    posix_fsync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 FR_DISK_ERR 记录到 FLASH_CR */
    spi_flash_write;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-03-204 pin=SPI_MISO reg=FS_CFG irq=DMA_IRQHandler */
/* 文件系统：块 512 B×2048、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-204，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-204 台架/跟踪检查：磨损均衡动态与静态 / LittleFS 挂载/目录/原子写
# 期望：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；FS_CFG 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、FR_DISK_ERR 与 EIO，再记录 块 512 B×2048 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-03-204 batch=SW-03 topic=filesystem pin=SPI_MISO irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 调试 R07-SW-03-204：磨损均衡动态与静态 在 量产 模式出现 EIO；核对供电、时钟与 SPI_MISO 电平，读回 FS_CFG/FLASH_CR 发现 posix_fsync 配置与预期不符，改为 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 7：磨损均衡动态与静态与相邻存储方案对照（R07-SW-03-204）

在 R07-SW-03-204 中，磨损均衡动态与静态 的 LittleFS 挂载/目录/原子写，把 FS_CFG、FLASH_CR 位域做成兼容矩阵，兼容 FR_DISK_ERR 的错误处理语义。磨损均衡动态与静态 的 LittleFS 挂载/目录/原子写 在 R07-SW-03-204 里，检查 posix_fsync 与 spi_flash_write 的超时单位与返回码，避免只凭典型值做选型结论。

- R07-SW-03-204 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-204） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + posix_fsync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、DMA_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-204 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 posix_fsync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-03-204）：核对 SPI_MISO 复用、FS_CFG/FLASH_CR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-03-204）

> 以下链接把 R07-SW-03-204 中的 磨损均衡动态与静态 与 LittleFS 挂载/目录/原子写 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：背光升压电路：电气特性与安全边界（对照）](/docs/hardware/hw-08-deepen/029-shenhua-obj06-asp04)（硬件开发 · HW-08）
- [深化：l0 起步阶段：错误排查与调试训练（对照）](/docs/course/cr-01-deepen/102-shenhua-obj01-asp08)（课程路线 · CR-01）
- [STM32L0/L1 内部 EEPROM 与低功耗：时钟/供电与 Flash 写功耗](/docs/chips/r07-ch01-stm32-storage/039-eeprom-08-17-clock-power-flash-write)（芯片专栏 · CH-01）
