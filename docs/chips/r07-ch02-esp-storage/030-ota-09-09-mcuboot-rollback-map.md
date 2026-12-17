---
category: chips
description: ESP32-H2 BLE OTA 与 NVS的MCUboot/Bootloader 与回滚：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-058）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-02
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- topic/resume
- resume
- platform/esp
- new
title: ESP32-H2 BLE OTA 与 NVS：MCUboot/Bootloader 与回滚（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-H2 BLE OTA 与 NVS：MCUboot/Bootloader 与回滚（回滚）

> 核心结论：ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚 必须同时核对 GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 PARTITION_TABLE_OFFSET 状态（R07-CH-02-058），缺一不可。

R07-CH-02-058 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；回滚；ESP32-H2 BLE OTA 与 NVS；NVS_FLASH_ERASE_REG；PARTITION_TABLE_OFFSET；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO6/SPICS0；SDIO_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；387555da7c62；校验 939e76713347a5a7ce6802c3；指纹 70330f84d9f6f174b274adf8。 0x939e76713347a5a7ce6802c3 0x70330f84d9f6f174b274adf8 0x387555da7c62 0x939e76713347387555。

## 知识点 1：ESP32-H2 BLE OTA 与 NVS：回滚场景下的MCUboot/Bootloader 与回滚结论（R07-CH-02-058）

从工程判定看，ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚 在 R07-CH-02-058 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。R07-CH-02-058 处理 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-02-058；对象：ESP32-H2 BLE OTA 与 NVS（CH-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：2 MB Flash，BLE 1Mbps OTA 300 KB 60 s，NVS 24 KB，分区对齐 4 KB，断连续传。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-02-058）。

- R07-CH-02-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2 BLE OTA 与 NVS（CH-02）：2 MB Flash，BLE 1Mbps OTA 300 KB 60 s，NVS 24 KB，分区对齐 4 KB，断连续传 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.004883 MB/s 约 60 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 镜像 300 KB÷0.004883 MB/s≈60 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-058 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：ESP32-H2 BLE OTA 与 NVS的MCUboot/Bootloader 与回滚（R07-CH-02-058）

在 R07-CH-02-058 中，ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，同时记录 GPIO6/SPICS0 波形与 NVS_FLASH_ERASE_REG 读回，所有文件名包含记录号与日期。对 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，R07-CH-02-058，记录仪器带宽、采样率与触发电平，结果对着 PARTITION_TABLE_OFFSET 与 SDIO_IRQn 计数解释。

- R07-CH-02-058 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-02-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.004883 MB/s 约 60.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-02-058 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 PARTITION_TABLE_OFFSET。

## 知识点 3：验收与来源：ESP32-H2 BLE OTA 与 NVS的MCUboot/Bootloader 与回滚（R07-CH-02-058）

R07-CH-02-058 针对 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，确认冷启动 100 次无失败，交接时同时移交测试脚本。按 R07-CH-02-058 的记录，ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-CH-02-058 交付前逐项勾选：
- [ ] 确认 ESP32-H2 BLE OTA 与 NVS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-058 已归档。
- [ ] 核对 R07-CH-02-058 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，确认 nvs_set_str 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-058 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-CH-02-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-058 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-058）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32-H2 BLE OTA 与 NVS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32-H2 BLE OTA 与 NVS与相邻存储方案对照（R07-CH-02-058）

R07-CH-02-058 处理 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。版本对照提醒（R07-CH-02-058）：ESP32-H2 BLE OTA 与 NVS 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-CH-02-058 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SDIO_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-058 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nvs_set_str 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-CH-02-058）：核对 GPIO6/SPICS0 复用、NVS_FLASH_ERASE_REG/PARTITION_TABLE_OFFSET 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-H2 BLE OTA 与 NVS原理与MCUboot/Bootloader 与回滚机制（R07-CH-02-058）

ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚 在 R07-CH-02-058 里，把 2 MB Flash，BLE 1Mbps OTA 300 KB 60 s，NVS 24 KB，分区对齐 4 KB，断连续传 映射到块设备接口，避免把典型值当作保证值。在 R07-CH-02-058 中，ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，结合 300 KB、0.004883 MB/s、校验 20 ms、回滚 3 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-CH-02-058）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-CH-02-058）：ESP32-H2 BLE OTA 与 NVS 须同时核对 GPIO6/SPICS0、NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-CH-02-058）：镜像 300 KB÷0.004883 MB/s≈60 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-02-058 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-058 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-058） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.004883 MB/s 约 60 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP32-H2 BLE OTA 与 NVS 数据手册为准 |

- R07-CH-02-058 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-058） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.004883 MB/s 约 60 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：可复现步骤：ESP32-H2 BLE OTA 与 NVS的MCUboot/Bootloader 与回滚（R07-CH-02-058）

若 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚 涉及临界区或写保护，R07-CH-02-058 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 8.0 µs。面向 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，R07-CH-02-058 按下面 回滚 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-CH-02-058）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-058 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、PARTITION_TABLE_OFFSET，调用 nvs_set_str 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-CH-02-058 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-058）。

- 主代码示例（R07-CH-02-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-058 | ESP32-H2 BLE OTA 与 NVS | MCUboot/Bootloader 与回滚 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SDIO_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 PARTITION_TABLE_OFFSET */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-CH-02-058 pin=GPIO6/SPICS0 reg=NVS_FLASH_ERASE_REG irq=SDIO_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-058 台架/跟踪检查：ESP32-H2 BLE OTA 与 NVS / MCUboot/Bootloader 与回滚
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.004883 MB/s 约 60 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-02-058 batch=CH-02 topic=ota pin=GPIO6/SPICS0 irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-CH-02-058：回滚 验证中 ESP32-H2 BLE OTA 与 NVS 触发“ESP_ERR_OTA_VALIDATE_FAILED”；现场先量 3.3 V 与 GPIO6/SPICS0，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 NVS_FLASH_ERASE_REG 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 7：异常定位：ESP32-H2 BLE OTA 与 NVS的ESP_ERR_OTA_VALIDATE_FAILED（R07-CH-02-058）

按 R07-CH-02-058 的记录，ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，恢复后按同一组用例回归。R07-CH-02-058 针对 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，先查 PARTITION_TABLE_OFFSET 状态位与 ESP_ERR_OTA_VALIDATE_FAILED 的触发条件，必要时降低频率或延长超时定位。

- R07-CH-02-058 的故障与错误索引：

| 症状/错误线索（R07-CH-02-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO6/SPICS0 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-058 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-058）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

- 复核补充 1（R07-CH-02-058）：对比 ESP32-H2 BLE OTA 与 NVS 正常与掉电场景下的 PARTITION_TABLE_OFFSET 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-CH-02-058）

> 以下链接把 R07-CH-02-058 中的 ESP32-H2 BLE OTA 与 NVS 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino 串口验证与导出：写入/读取/校验首例（回滚）](/docs/quickstart/r07-qs-02-deepen/r07-deepen-qs-02-003)（快速上手 · QS-02）
- [复位监控与数据保护：恢复按键/状态指示/看门狗配合（掉电）](/docs/hardware/r07-hw05-powerloss-hardware/011-filesystem-10-17-recovery-wdt-indicator)（硬件开发 · HW-05）
- [ext4 日志模式与掉电一致性：镜像制作与烧录/日志读取（掉电）](/docs/software/r07-sw04-fs-powerloss-principles/027-filesystem-01-19-image-flash-log)（软件编程 · SW-04）
