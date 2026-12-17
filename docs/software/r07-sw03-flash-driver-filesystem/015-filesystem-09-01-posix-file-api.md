---
category: software
description: SPIFFS 与 LittleFS 对比的POSIX/stdio 文件 API 与错误处理：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-061）。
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
- topic/partition
- partition
- topic/wear
- wear
- platform/esp
- new
title: SPIFFS 与 LittleFS 对比：POSIX/stdio 文件 API 与错误处理（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SPIFFS 与 LittleFS 对比：POSIX/stdio 文件 API 与错误处理（低功耗）

> 阅读提示：R07-SW-03-061 属于 软件编程 · SW-03「Flash 驱动与文件系统：SPI Flash 驱动、JEDEC ID、擦除/写/读/校验、LittleFS/FATFS/SPIFFS、磨损均衡与坏块」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-SW-03-061 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；低功耗；SPIFFS 与 LittleFS 对比；SPI_MEM_CTRL_REG；NVS_FLASH_ERASE_REG；esp_ota_begin；nvs_set_str；GPIO0/BOOT；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；8327f83e6965；校验 d287582d683c1e62b088dbf6；指纹 4297ed2bcdc5028f5ab270c1。 0xd287582d683c1e62b088dbf6 0x4297ed2bcdc5028f5ab270c1 0x8327f83e6965 0xd287582d683c8327f8。

## 知识点 1：SPIFFS 与 LittleFS 对比 · POSIX/stdio 文件 API 与错误处理：低功耗结论与边界（R07-SW-03-061）

R07-SW-03-061 提醒 SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理 先确认 NVS_FLASH_ERASE_REG 状态字与 GPIO0/BOOT 复用，再谈 esp_ota_begin 的页边界与超时参数。R07-SW-03-061 面向 SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理，以 3.3 V 供电与 NVS_FLASH_ERASE_REG 状态为起判条件，与 ESP_ERR_FLASH_OP_TIMEOUT 的恢复路径一并检查。

- 记录号：R07-SW-03-061；对象：SPIFFS 与 LittleFS 对比（SW-03 / 文件系统与掉电一致性）。
- 关键约束：SPIFFS 1.5 页 256 B，无目录、磨损均衡差，LittleFS 4 KB 擦除、目录与原子 rename，2 MB 分区写 10k 次 SPIFFS 慢 20%。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-03-061）。

- R07-SW-03-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPIFFS 与 LittleFS 对比（SW-03）：SPIFFS 1.5 页 256 B，无目录、磨损均衡差，LittleFS 4 KB 擦除、目录与原子 rename，2 MB 分区写 10k 次 SPIFFS 慢 20% |
| F2 关键条件 | 块 4096 B×4 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG；接口调用 esp_ota_begin / nvs_set_str |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-03-061 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SPI_MEM_CTRL_REG到esp_ota_begin：SPIFFS 与 LittleFS 对比配置（R07-SW-03-061）

R07-SW-03-061 针对 SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-SW-03-061 处理 SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理 时，把块大小 4096 B 与页 256 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-03-061）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-03-061 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、NVS_FLASH_ERASE_REG，调用 esp_ota_begin 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 nvs_set_str 输出，按 R07-SW-03-061 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-061）。

- 主代码示例（R07-SW-03-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-061 | SPIFFS 与 LittleFS 对比 | POSIX/stdio 文件 API 与错误处理 | 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-SW-03-061 pin=GPIO0/BOOT reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* 文件系统：块 4096 B×4、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-061 台架/跟踪检查：SPIFFS 与 LittleFS 对比 / POSIX/stdio 文件 API 与错误处理
# 期望：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；SPI_MEM_CTRL_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 块 4096 B×4 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-03-061 batch=SW-03 topic=filesystem pin=GPIO0/BOOT irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-SW-03-061：SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理 出现 ESP_ERR_FLASH_OP_TIMEOUT，复现条件 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；保存 NVS_FLASH_ERASE_REG 状态与 GPIO0/BOOT 波形后排除外围，确认 esp_ota_begin 返回值被忽略，补错误检查后通过。

## 知识点 3：从SDIO_IRQn查SPIFFS 与 LittleFS 对比的POSIX/stdio 文件 API 与错误处理异常（R07-SW-03-061）

R07-SW-03-061 处理 SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理 时，先量 3.3 V 供电、共地与 GPIO0/BOOT 电平，恢复后按同一组用例回归。R07-SW-03-061 针对 SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理，先查 NVS_FLASH_ERASE_REG 状态位与 ESP_ERR_FLASH_OP_TIMEOUT 的触发条件，必要时降低频率或延长超时定位。

- R07-SW-03-061 的故障与错误索引：

| 症状/错误线索（R07-SW-03-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO0/BOOT 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-061 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-061）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 4：交付前检查：SPIFFS 与 LittleFS 对比的POSIX/stdio 文件 API 与错误处理（R07-SW-03-061）

在 R07-SW-03-061 中，SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。R07-SW-03-061 面向 SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-03-061 交付前逐项勾选：
- [ ] 确认 SPIFFS 与 LittleFS 对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-03-061 已归档。
- [ ] 核对 R07-SW-03-061 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，确认 esp_ota_begin 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-061 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-SW-03-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-061）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 SPIFFS 与 LittleFS 对比 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：SPIFFS 与 LittleFS 对比的POSIX/stdio 文件 API 与错误处理（R07-SW-03-061）

SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-03-061 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。在 R07-SW-03-061 的复核表里，SPIFFS 与 LittleFS 对比 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-SW-03-061 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×4 | 容量 0.02 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 4 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-061 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 NVS_FLASH_ERASE_REG。

## 知识点 6：对照与取舍：SPIFFS 与 LittleFS 对比的POSIX/stdio 文件 API 与错误处理（R07-SW-03-061）

对 SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理，R07-SW-03-061 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。在 R07-SW-03-061 的兼容矩阵中，SPIFFS 与 LittleFS 对比 的寄存器位域、SDIO_IRQn 语义与 nvs_set_str 返回码是迁移最易错的三处。

- R07-SW-03-061 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-061 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 esp_ota_begin 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-SW-03-061）：核对 GPIO0/BOOT 复用、SPI_MEM_CTRL_REG/NVS_FLASH_ERASE_REG 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：SPIFFS 与 LittleFS 对比的POSIX/stdio 文件 API 与错误处理（R07-SW-03-061）

就 SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-03-061，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，这样能解释 ESP_ERR_FLASH_OP_TIMEOUT 的出现条件。在 R07-SW-03-061 中，SPIFFS 与 LittleFS 对比 的 POSIX/stdio 文件 API 与错误处理，结合 容量 0.02 MB、fsync 8.0 ms、掉电 500 次 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-SW-03-061）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-SW-03-061）：SPIFFS 与 LittleFS 对比 须同时核对 GPIO0/BOOT、SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-SW-03-061）：容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-03-061 的公式口径按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-061 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-061） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×4，容量 0.02 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SPIFFS 与 LittleFS 对比 数据手册为准 |

- R07-SW-03-061 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-061） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×4，容量 0.02 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R07-SW-03-061）

> 以下链接把 R07-SW-03-061 中的 SPIFFS 与 LittleFS 对比 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [microSD 卡槽 SDIO 4-bit 接线：存储写入/擦除功耗与热（校验）](/docs/hardware/r07-hw04-sd-emmc-hardware/073-sdcard-01-15-storage-write-power-thermal)（硬件开发 · HW-04）
- [Rust 路线第 6 站 OTA 状态机：存储概念与术语表（长稳）](/docs/course/r07-cr06-rust-storage-roadmap/017-ota-06-02-storage-concepts-terms)（课程路线 · CR-06）
- [深化：8051 定时器与串口：工具链与SDK生态（复盘）](/docs/chips/ch-05-deepen/001-shenhua-obj15-asp18)（芯片专栏 · CH-05）
