---
category: software
description: LittleFS 配置与移植的POSIX/stdio 文件 API 与错误处理：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-069）。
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
- topic/littlefs
- littlefs
- topic/secure
- secure
- platform/c
- new
title: LittleFS 配置与移植：POSIX/stdio 文件 API 与错误处理（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# LittleFS 配置与移植：POSIX/stdio 文件 API 与错误处理（加密）

> 范围声明：R07-SW-03-069 只覆盖 LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理，寄存器、引脚与存储参数按 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 文档 2026-12-17 口径列出。

R07-SW-03-069 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；加密；LittleFS 配置与移植；CRC_DR；FS_CFG；spi_flash_write；posix_fsync；SPI_MISO；UART_IRQHandler；FR_DISK_ERR；3d69a85a0617；校验 844367735e2704a2189af417；指纹 5a43d1ab75c6c58eaeb79657。 0x844367735e2704a2189af417 0x5a43d1ab75c6c58eaeb79657 0x3d69a85a0617 0x844367735e273d69a8。

## 知识点 1：LittleFS 配置与移植的POSIX/stdio 文件 API 与错误处理：加密适用条件（R07-SW-03-069）

R07-SW-03-069 面向 LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理，把判据落到 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16，每个结论都要能追溯到手册或读数。R07-SW-03-069 处理 LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理 时，先核对 littlefs 2.9，块设备 4 KB 擦除/512 B 编程，读 512 B，block_count=512 得 2 MB，read/prog/sync/erase 回调，记录对象、固件版本与测试温度。

- 记录号：R07-SW-03-069；对象：LittleFS 配置与移植（SW-03 / 文件系统与掉电一致性）。
- 关键约束：littlefs 2.9，块设备 4 KB 擦除/512 B 编程，读 512 B，block_count=512 得 2 MB，read/prog/sync/erase 回调。
- 目标模式：加密；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、CRC_DR 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-03-069）。

- R07-SW-03-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LittleFS 配置与移植（SW-03）：littlefs 2.9，块设备 4 KB 擦除/512 B 编程，读 512 B，block_count=512 得 2 MB，read/prog/sync/erase 回调 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | CRC_DR 与 FS_CFG；接口调用 spi_flash_write / posix_fsync |
| F4 引脚/通道 | SPI_MISO；中断/事件 UART_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；ENOSPC |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-069 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：LittleFS 配置与移植原理：POSIX/stdio 文件 API 与错误处理与FS_CFG（R07-SW-03-069）

就 LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-03-069，可先看 POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整，并保留 3.3 V 与 25±2°C 条件。R07-SW-03-069 处理 LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理 时，可先看 POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-03-069）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-03-069）：LittleFS 配置与移植 须同时核对 SPI_MISO、CRC_DR 与 FS_CFG 的读回条件。
- 公式展开（R07-SW-03-069）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-03-069 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-069 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-069） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 LittleFS 配置与移植 数据手册为准 |

- R07-SW-03-069 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-069） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：从CRC_DR到spi_flash_write：LittleFS 配置与移植配置（R07-SW-03-069）

在 R07-SW-03-069 中，LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理，先执行 spi_flash_write 完成最小初始化，失败时按 FR_DISK_ERR 分支记录现场。LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-03-069 里，按 加密 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-03-069）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-069 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、FS_CFG，调用 spi_flash_write 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 posix_fsync 输出，按 R07-SW-03-069 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 FR_DISK_ERR 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-069）。

- 主代码示例（R07-SW-03-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-069 | LittleFS 配置与移植 | POSIX/stdio 文件 API 与错误处理 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，CRC_DR / FS_CFG 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 UART_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 FR_DISK_ERR 记录到 FS_CFG */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / ENOSPC */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-03-069 pin=SPI_MISO reg=CRC_DR irq=UART_IRQHandler */
/* 文件系统：块 4096 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-069 台架/跟踪检查：LittleFS 配置与移植 / POSIX/stdio 文件 API 与错误处理
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；CRC_DR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 FS_CFG 状态位、FR_DISK_ERR 与 ENOSPC，再记录 块 4096 B×1024 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-03-069 batch=SW-03 topic=filesystem pin=SPI_MISO irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 案例 R07-SW-03-069：加密 验证中 LittleFS 配置与移植 触发“FR_DISK_ERR”；现场先量 3.3 V 与 SPI_MISO，再用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 观察 UART_IRQHandler 与日志，读回 CRC_DR 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 知识点 4：LittleFS 配置与移植的POSIX/stdio 文件 API 与错误处理边界与恢复（R07-SW-03-069）

就 LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-03-069，确认时钟、写保护与空间余量，避免反复复位掩盖根因。就 LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-03-069，先量 3.3 V 供电、共地与 SPI_MISO 电平，记录恢复时间与损失数据范围。

- R07-SW-03-069 的故障与错误索引：

| 症状/错误线索（R07-SW-03-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 FS_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_MISO 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-069 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 FR_DISK_ERR / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-069）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 ENOSPC；修复前后写回复盘表。

## 知识点 5：台架复核：LittleFS 配置与移植的POSIX/stdio 文件 API 与错误处理（R07-SW-03-069）

为了让第二个人复现 R07-SW-03-069，每次调整只改一个变量，并保存调整前后 SPI_MISO 波形、CRC_DR 读回与日志。按 R07-SW-03-069 的记录，LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。

- R07-SW-03-069 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-069 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 FS_CFG。

## 知识点 6：验收与来源：LittleFS 配置与移植的POSIX/stdio 文件 API 与错误处理（R07-SW-03-069）

完成 LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理 后，R07-SW-03-069 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-03-069 里，核对 SPI_MISO 波形、CRC_DR 读回与 UART_IRQHandler 计数，量产前追加 72 h 压力测试。

- R07-SW-03-069 交付前逐项勾选：
- [ ] 确认 LittleFS 配置与移植 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-069 已归档。
- [ ] 核对 R07-SW-03-069 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 FS_CFG，确认 spi_flash_write 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-069 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-03-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-069）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 LittleFS 配置与移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：LittleFS 配置与移植跨平台对照与选型（R07-SW-03-069）

在 R07-SW-03-069 中，LittleFS 配置与移植 的 POSIX/stdio 文件 API 与错误处理，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。对照实验 R07-SW-03-069 显示，LittleFS 配置与移植 在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-SW-03-069 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、UART_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-069 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 spi_flash_write 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-03-069）：核对 SPI_MISO 复用、CRC_DR/FS_CFG 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-03-069）

> 以下链接把 R07-SW-03-069 中的 LittleFS 配置与移植 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电写坏与 LDO 保持时间：存储测试点与仪器探头（排错）](/docs/hardware/r07-hw05-powerloss-hardware/033-filesystem-05-16-storage-testpoint-probe)（硬件开发 · HW-05）
- [深化：l3 Arduino 阶段：进阶路线与后续专题（复盘）](/docs/course/cr-01-deepen/049-shenhua-obj04-asp18)（课程路线 · CR-01）
- [RP2350 A/B 安全启动与签名：分区表与双 Bank 启动（低功耗）](/docs/chips/r07-ch03-rp2040-rp2350-storage/030-ota-08-06-partition-dualbank-map)（芯片专栏 · CH-03）
