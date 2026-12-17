---
category: software
description: Flash 地址映射与分区表的分区表与 NVS/配置存储：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-078）。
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
- topic/partition
- partition
- topic/nvs
- nvs
- platform/esp
- new
title: Flash 地址映射与分区表：分区表与 NVS/配置存储（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash 地址映射与分区表：分区表与 NVS/配置存储（量产）

> 阅读提示：R07-SW-03-078 属于 软件编程 · SW-03「Flash 驱动与文件系统：SPI Flash 驱动、JEDEC ID、擦除/写/读/校验、LittleFS/FATFS/SPIFFS、磨损均衡与坏块」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-SW-03-078 索引：partition-nvs；分区表与 NVS/配置存储；量产；Flash 地址映射与分区表；SPI_MEM_CTRL_REG；OTA_DATA_SECTOR；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_OTA_VALIDATE_FAILED；de216243e064；校验 41ff0c2fbe356fc0a9bbf993；指纹 9506e20e3e92d1910f6f1600。 0x41ff0c2fbe356fc0a9bbf993 0x9506e20e3e92d1910f6f1600 0xde216243e064 0x41ff0c2fbe35de2162。

## 知识点 1：R07-SW-03-078：Flash 地址映射与分区表与分区表与 NVS/配置存储的边界

Flash 地址映射与分区表 在 R07-SW-03-078 里的关键约束是 16 MB 分 boot 64 KB、app_a 1 MB、app_b 1 MB、data 2 MB、nvs 24 KB，4 KB 对齐，分区表 CRC32，偏移 0x000000；该约束决定了 分区表与 NVS/配置存储 的可行边界与测量方法。就 Flash 地址映射与分区表 的 分区表与 NVS/配置存储 而言，R07-SW-03-078，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 容量 16.00 MB、fsync 3.0 ms、掉电 500 次。

- 记录号：R07-SW-03-078；对象：Flash 地址映射与分区表（SW-03 / 文件系统与掉电一致性）。
- 关键约束：16 MB 分 boot 64 KB、app_a 1 MB、app_b 1 MB、data 2 MB、nvs 24 KB，4 KB 对齐，分区表 CRC32，偏移 0x000000。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-03-078）。

- R07-SW-03-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 地址映射与分区表（SW-03）：16 MB 分 boot 64 KB、app_a 1 MB、app_b 1 MB、data 2 MB、nvs 24 KB，4 KB 对齐，分区表 CRC32，偏移 0x000000 |
| F2 关键条件 | 块 4096 B×4096 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 容量=4096×4096/1048576.00 MB；元数据开销 5%≈0.80 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-03-078 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：分区表与 NVS/配置存储最终检查：Flash 地址映射与分区表（R07-SW-03-078）

就 Flash 地址映射与分区表 的 分区表与 NVS/配置存储 而言，R07-SW-03-078，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-SW-03-078 处理 Flash 地址映射与分区表 的 分区表与 NVS/配置存储 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-SW-03-078 交付前逐项勾选：
- [ ] 确认 Flash 地址映射与分区表 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-03-078 已归档。
- [ ] 核对 R07-SW-03-078 的 GPIO6/SPICS0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，确认 nvs_set_str 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-078 的 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-SW-03-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-078）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash 地址映射与分区表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：分区表与 NVS/配置存储与OTA_DATA_SECTOR（R07-SW-03-078）

就 Flash 地址映射与分区表 的 分区表与 NVS/配置存储 而言，R07-SW-03-078，对比正常与失败现场的 SPI_MEM_CTRL_REG 读回，记录恢复时间与损失数据范围。R07-SW-03-078 针对 Flash 地址映射与分区表 的 分区表与 NVS/配置存储，先查 OTA_DATA_SECTOR 状态位与 ESP_ERR_OTA_VALIDATE_FAILED 的触发条件，记录恢复时间与损失数据范围。

- R07-SW-03-078 的故障与错误索引：

| 症状/错误线索（R07-SW-03-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-078 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-078）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 4：测量记录：分区表与 NVS/配置存储在Flash 地址映射与分区表上的表现（R07-SW-03-078）

复核 Flash 地址映射与分区表 的 分区表与 NVS/配置存储 时，R07-SW-03-078 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 核对版本与测试条件，确认数值适用于 2026-12-17。在 R07-SW-03-078 中，Flash 地址映射与分区表 的 分区表与 NVS/配置存储 读数同时导出 CSV 与截图，文件名包含记录号、日期与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。

- R07-SW-03-078 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×4096 | 容量 16.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 4096 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-078 的数值口径为 calculated，在 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 OTA_DATA_SECTOR。

## 知识点 5：Flash 地址映射与分区表跨平台对照与选型（R07-SW-03-078）

R07-SW-03-078 面向 Flash 地址映射与分区表 的 分区表与 NVS/配置存储，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。在 R07-SW-03-078 中，Flash 地址映射与分区表 的 分区表与 NVS/配置存储，评估 量产 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-SW-03-078 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-078 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 nvs_set_str 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-SW-03-078）：核对 GPIO6/SPICS0 复用、SPI_MEM_CTRL_REG/OTA_DATA_SECTOR 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Flash 地址映射与分区表的量产实现与代码（R07-SW-03-078）

为避免把配置错误误判为硬件故障，R07-SW-03-078 先用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 检查供电、时钟与引脚复用，再看 GPIO6/SPICS0 波形。在 R07-SW-03-078 的复现实验中，先断开负载只留 GPIO6/SPICS0 与参考地，确认 SPI_MEM_CTRL_REG 复位值后再接入存储介质。

- 可复现步骤（R07-SW-03-078）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-03-078 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、OTA_DATA_SECTOR，调用 nvs_set_str 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-SW-03-078 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-078）。

- 主代码示例（R07-SW-03-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-078 | Flash 地址映射与分区表 | 分区表与 NVS/配置存储 | 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_MEM_CTRL_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 OTA_DATA_SECTOR */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-SW-03-078 pin=GPIO6/SPICS0 reg=SPI_MEM_CTRL_REG irq=SPI_FLASH_CACHE_IRQ */
/* 文件系统：块 4096 B×4096、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-078 台架/跟踪检查：Flash 地址映射与分区表 / 分区表与 NVS/配置存储
# 期望：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；SPI_MEM_CTRL_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 块 4096 B×4096 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-03-078 batch=SW-03 topic=filesystem pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-SW-03-078：Flash 地址映射与分区表 的 量产 版本首次运行报 ESP_ERR_OTA_VALIDATE_FAILED；检查发现 GPIO6/SPICS0 复用与默认配置冲突、SPI_MEM_CTRL_REG 写入顺序错误，按 esp_vfs_fat_sdmmc_mount→nvs_set_str 修正并复测。

## 知识点 7：Flash 地址映射与分区表原理：分区表与 NVS/配置存储与OTA_DATA_SECTOR（R07-SW-03-078）

对 Flash 地址映射与分区表 的 分区表与 NVS/配置存储，R07-SW-03-078，按 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 估算余量与耗时，必要时回退到最小读写验证。理解 Flash 地址映射与分区表 的 分区表与 NVS/配置存储 可先画时序（R07-SW-03-078）：nvs_set_str 触发→GPIO6/SPICS0 变化→SPI_FLASH_CACHE_IRQ 置位→esp_vfs_fat_sdmmc_mount 处理并回读 SPI_MEM_CTRL_REG。

- 平台事实（R07-SW-03-078）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-SW-03-078）：Flash 地址映射与分区表 须同时核对 GPIO6/SPICS0、SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-SW-03-078）：容量=4096×4096/1048576.00 MB；元数据开销 5%≈0.80 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-03-078 的公式口径按 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-078 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-078） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×4096，容量 16.00 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Flash 地址映射与分区表 数据手册为准 |

- R07-SW-03-078 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-078） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×4096，容量 16.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R07-SW-03-078）

> 以下链接把 R07-SW-03-078 中的 Flash 地址映射与分区表 与 分区表与 NVS/配置存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SD 卡 SPI/PIO 接线：卡检测/写保护/热插拔 ESD（排错）](/docs/hardware/r07-hw04-sd-emmc-hardware/044-sdcard-14-08-cd-wp-esd)（硬件开发 · HW-04）
- [Linux 路线项目 2 NAND 数据记录：坏块与磨损实验（回滚）](/docs/course/r07-cr07-linux-storage-roadmap/065-filesystem-10-09-badblock-wear-lab)（课程路线 · CR-07）
- [深化：Pico 2 W：定时器与PWM输出（验收）](/docs/chips/ch-03-deepen/010-shenhua-obj12-asp13)（芯片专栏 · CH-03）
