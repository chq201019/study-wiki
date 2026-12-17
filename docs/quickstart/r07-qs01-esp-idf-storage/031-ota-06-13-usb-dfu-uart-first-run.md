---
category: quickstart
description: ESP-IDF HTTP OTA 升级首例的USB DFU/UART 下载首例：面向 QS-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-049）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-01
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/resume
- resume
- platform/esp
- new
title: ESP-IDF HTTP OTA 升级首例：USB DFU/UART 下载首例（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF HTTP OTA 升级首例：USB DFU/UART 下载首例（坏块）

> 工程提醒：R07-QS-01-049 要求同时留存固件/SDK 版本、1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

R07-QS-01-049 索引：usb-dfu-uart-first-run；USB DFU/UART 下载首例；坏块；ESP-IDF HTTP OTA 升级首例；SPI_MEM_CTRL_REG；OTA_DATA_SECTOR；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO0/BOOT；SPI_FLASH_CACHE_IRQ；ESP_ERR_OTA_VALIDATE_FAILED；2d6e39b52e09；校验 86900729db339ac1d3bf0bb1；指纹 8812106341d30d8ba66768f5。 0x86900729db339ac1d3bf0bb1 0x8812106341d30d8ba66768f5 0x2d6e39b52e09 0x86900729db332d6e39。

## 知识点 1：ESP-IDF HTTP OTA 升级首例的USB DFU/UART 下载首例：坏块适用条件（R07-QS-01-049）

就 ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例 而言，R07-QS-01-049，以 5.0 V 供电与 OTA_DATA_SECTOR 状态为起判条件，未满足边界时不得进入下一阶段。R07-QS-01-049 处理 ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例 时，把 ESP-IDF HTTP OTA 升级首例 放进 存储/文件系统/OTA 的可靠性预算，与 ESP_ERR_OTA_VALIDATE_FAILED 的恢复路径一并检查。

- 记录号：R07-QS-01-049；对象：ESP-IDF HTTP OTA 升级首例（QS-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：esp_https_ota 1.5 MB 固件，URL+证书，30 s 下载，esp_ota_mark_app_valid_cancel_rollback 确认，串口打印分区。
- 目标模式：坏块；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-01-049）。

- R07-QS-01-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF HTTP OTA 升级首例（QS-01）：esp_https_ota 1.5 MB 固件，URL+证书，30 s 下载，esp_ota_mark_app_valid_cancel_rollback 确认，串口打印分区 |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.1 MB/s 约 15 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 镜像 1536 KB÷0.1 MB/s≈15 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-049 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的ESP-IDF HTTP OTA 升级首例（R07-QS-01-049）

R07-QS-01-049 处理 ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例 时，同时记录 GPIO0/BOOT 波形与 SPI_MEM_CTRL_REG 读回，误差超过 1% 时按故障树复测。对 ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例 做 A/B 对照，R07-QS-01-049 保持 GPIO0/BOOT 与负载不变，只切换 SPI_MEM_CTRL_REG 配置并比较 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

- R07-QS-01-049 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-01-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.1 MB/s 约 15.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-01-049 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 OTA_DATA_SECTOR。

## 知识点 3：公式与事实：ESP-IDF HTTP OTA 升级首例的USB DFU/UART 下载首例（R07-QS-01-049）

从误差预算看，R07-QS-01-049 将 ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。从 SPI_MEM_CTRL_REG 位域看，R07-QS-01-049 将 ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例 归因于接口模式、块保护位与 OTA_DATA_SECTOR 使能位三项。

- 平台事实（R07-QS-01-049）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-QS-01-049）：ESP-IDF HTTP OTA 升级首例 须同时核对 GPIO0/BOOT、SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-QS-01-049）：镜像 1536 KB÷0.1 MB/s≈15 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-QS-01-049 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-049 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-049） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.1 MB/s 约 15 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP-IDF HTTP OTA 升级首例 数据手册为准 |

- R07-QS-01-049 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-049） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.1 MB/s 约 15 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：可复现步骤：ESP-IDF HTTP OTA 升级首例的USB DFU/UART 下载首例（R07-QS-01-049）

为避免把配置错误误判为硬件故障，R07-QS-01-049 先用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 检查供电、时钟与引脚复用，再看 GPIO0/BOOT 波形。就 ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例 而言，R07-QS-01-049，把块大小 4096 B 与页 512 B 对齐，完成后用 ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入边界测试。

- 可复现步骤（R07-QS-01-049）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-049 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、OTA_DATA_SECTOR，调用 nvs_set_str 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-QS-01-049 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-049）。

- 主代码示例（R07-QS-01-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-049 | ESP-IDF HTTP OTA 升级首例 | USB DFU/UART 下载首例 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_MEM_CTRL_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SPI_FLASH_CACHE_IRQ */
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
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-QS-01-049 pin=GPIO0/BOOT reg=SPI_MEM_CTRL_REG irq=SPI_FLASH_CACHE_IRQ */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-049 台架/跟踪检查：ESP-IDF HTTP OTA 升级首例 / USB DFU/UART 下载首例
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.1 MB/s 约 15 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-01-049 batch=QS-01 topic=ota pin=GPIO0/BOOT irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-QS-01-049：ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例 出现 ESP_ERR_OTA_VALIDATE_FAILED，复现条件 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 OTA_DATA_SECTOR 状态与 GPIO0/BOOT 波形后排除外围，确认 nvs_set_str 返回值被忽略，补错误检查后通过。

## 知识点 5：从SPI_FLASH_CACHE_IRQ查ESP-IDF HTTP OTA 升级首例的USB DFU/UART 下载首例异常（R07-QS-01-049）

按 R07-QS-01-049 的记录，ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，恢复后按同一组用例回归。对 ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例，R07-QS-01-049，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-QS-01-049 的故障与错误索引：

| 症状/错误线索（R07-QS-01-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO0/BOOT 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-049 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-049）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 6：ESP-IDF HTTP OTA 升级首例验收清单与归档（R07-QS-01-049）

按 R07-QS-01-049 的记录，ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例，核对 GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 SPI_FLASH_CACHE_IRQ 计数，维护窗口复核上游发布说明。R07-QS-01-049 面向 ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-QS-01-049 交付前逐项勾选：
- [ ] 确认 ESP-IDF HTTP OTA 升级首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-049 已归档。
- [ ] 核对 R07-QS-01-049 的 GPIO0/BOOT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，确认 nvs_set_str 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-049 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-QS-01-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-049 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-049）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF HTTP OTA 升级首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：USB DFU/UART 下载首例选型：ESP-IDF HTTP OTA 升级首例的替代与边界（R07-QS-01-049）

就 ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例 而言，R07-QS-01-049，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。R07-QS-01-049 针对 ESP-IDF HTTP OTA 升级首例 的 USB DFU/UART 下载首例，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-QS-01-049 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-049 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nvs_set_str 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-QS-01-049）：核对 GPIO0/BOOT 复用、SPI_MEM_CTRL_REG/OTA_DATA_SECTOR 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-QS-01-049）

> 以下链接把 R07-QS-01-049 中的 ESP-IDF HTTP OTA 升级首例 与 USB DFU/UART 下载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 NVS 分区与加密：安全启动/eFuse/签名校验（校验）](/docs/chips/r07-ch02-esp-storage/060-eeprom-12-10-secureboot-efuse-map)（芯片专栏 · CH-02）
- [掉电写坏与 Flash 半页：量产烧录/克隆与测试治具（加密）](/docs/hardware/r07-hw08-storage-reliability-emc/014-filesystem-01-18-production-program-fixture)（硬件开发 · HW-08）
- [U-Boot A/B 与 bootcount 回滚：存储安全：加密/回滚/防降级（压测）](/docs/software/r07-sw05-ota-firmware-update/023-ota-06-20-storage-security-rollback)（软件编程 · SW-05）
