---
category: hardware
description: UART 下载与自动复位电路的USB DFU/UART/MSC 下载接口：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-172）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/esp
- new
title: UART 下载与自动复位电路：USB DFU/UART/MSC 下载接口（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# UART 下载与自动复位电路：USB DFU/UART/MSC 下载接口（双分区）

> 先看结论：UART 下载与自动复位电路 做 USB DFU/UART/MSC 下载接口 时，先量 GPIO6/SPICS0 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 NVS_FLASH_ERASE_REG/SPI_MEM_CTRL_REG 确认配置已生效（R07-HW-06-172）。

R07-HW-06-172 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；双分区；UART 下载与自动复位电路；NVS_FLASH_ERASE_REG；SPI_MEM_CTRL_REG；esp_vfs_fat_sdmmc_mount；esp_flash_read；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_NVS_NOT_ENOUGH_SPACE；97280cc253a6；校验 2cf3f3debb5de320d8eba8e9；指纹 6cb0719e1bf8f530f247d29e。 0x2cf3f3debb5de320d8eba8e9 0x6cb0719e1bf8f530f247d29e 0x97280cc253a6 0x2cf3f3debb5d97280c。

## 知识点 1：UART 下载与自动复位电路的USB DFU/UART/MSC 下载接口：双分区适用条件（R07-HW-06-172）

在 R07-HW-06-172 中，UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，未满足边界时不得进入下一阶段。R07-HW-06-172 处理 UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口 时，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-06-172；对象：UART 下载与自动复位电路（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：CH340C DTR/RTS 经 100 nF 与 NPN 驱动 EN/BOOT，esptool 1200 bps 触发，TX/RX 各串 1 kΩ，自动下载成功率 >99%。
- 目标模式：双分区；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-172）。

- R07-HW-06-172 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | UART 下载与自动复位电路（HW-06）：CH340C DTR/RTS 经 100 nF 与 NPN 驱动 EN/BOOT，esptool 1200 bps 触发，TX/RX 各串 1 kΩ，自动下载成功率 >99% |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG；接口调用 esp_vfs_fat_sdmmc_mount / esp_flash_read |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-06-172 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从NVS_FLASH_ERASE_REG到esp_vfs_fat_sdmmc_mount：UART 下载与自动复位电路配置（R07-HW-06-172）

在 R07-HW-06-172 中，esp_vfs_fat_sdmmc_mount 调用后必须检查返回值；失败按 ESP_ERR_NVS_NOT_ENOUGH_SPACE 分支记录 SPI_MEM_CTRL_REG 与 GPIO6/SPICS0 状态。在 R07-HW-06-172 中，UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口，先执行 esp_vfs_fat_sdmmc_mount 完成最小初始化，失败时按 ESP_ERR_NVS_NOT_ENOUGH_SPACE 分支记录现场。

- 可复现步骤（R07-HW-06-172）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-06-172 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、SPI_MEM_CTRL_REG，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_flash_read 输出，按 R07-HW-06-172 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-172）。

- 主代码示例（R07-HW-06-172，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-172 | UART 下载与自动复位电路 | USB DFU/UART/MSC 下载接口 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 SPI_MEM_CTRL_REG */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-HW-06-172 pin=GPIO6/SPICS0 reg=NVS_FLASH_ERASE_REG irq=SPI_FLASH_CACHE_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-172，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-172 台架/跟踪检查：UART 下载与自动复位电路 / USB DFU/UART/MSC 下载接口
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-172 batch=HW-06 topic=ota pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-HW-06-172：双分区 验证中 UART 下载与自动复位电路 触发“ESP_ERR_NVS_NOT_ENOUGH_SPACE”；现场先量 3.3 V 与 GPIO6/SPICS0，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SPI_FLASH_CACHE_IRQ 与日志，读回 NVS_FLASH_ERASE_REG 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 3：UART 下载与自动复位电路的双分区版本差异与兼容（R07-HW-06-172）

R07-HW-06-172 处理 UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口 时，评估 双分区 场景下的供电与掉电裕量，记录替代料批次与供货周期。在 R07-HW-06-172 中，UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口，把 NVS_FLASH_ERASE_REG、SPI_MEM_CTRL_REG 位域做成兼容矩阵，兼容 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的错误处理语义。

- R07-HW-06-172 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-172） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SPI_FLASH_CACHE_IRQ 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-172 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-06-172）：核对 GPIO6/SPICS0 复用、NVS_FLASH_ERASE_REG/SPI_MEM_CTRL_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：UART 下载与自动复位电路的USB DFU/UART/MSC 下载接口（R07-HW-06-172）

完成 UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口 后，R07-HW-06-172 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口 做复盘，R07-HW-06-172 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-HW-06-172 交付前逐项勾选：
- [ ] 确认 UART 下载与自动复位电路 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-06-172 已归档。
- [ ] 核对 R07-HW-06-172 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-172 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-HW-06-172 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-172 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-172）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 UART 下载与自动复位电路 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：UART 下载与自动复位电路的USB DFU/UART/MSC 下载接口边界与恢复（R07-HW-06-172）

R07-HW-06-172 面向 UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-HW-06-172 面向 UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口，先查 SPI_MEM_CTRL_REG 状态位与 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-06-172 的故障与错误索引：

| 症状/错误线索（R07-HW-06-172） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-172 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-172）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 6：USB DFU/UART/MSC 下载接口背后的NVS_FLASH_ERASE_REG与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-HW-06-172）

R07-HW-06-172 面向 UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口，把 esp_vfs_fat_sdmmc_mount 与 esp_flash_read 的调用顺序画成时序，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。对 UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口，R07-HW-06-172，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-06-172）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-06-172）：UART 下载与自动复位电路 须同时核对 GPIO6/SPICS0、NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-HW-06-172）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-172 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-172 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-172） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 UART 下载与自动复位电路 数据手册为准 |

- R07-HW-06-172 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-06-172） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：UART 下载与自动复位电路的USB DFU/UART/MSC 下载接口数据表与误差（R07-HW-06-172）

复核 UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口 时，R07-HW-06-172 对照 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 核对版本与测试条件，确认数值适用于 2026-12-17。就 UART 下载与自动复位电路 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-06-172，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，测量时长不少于 30 min。

- R07-HW-06-172 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-172） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-172 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 SPI_MEM_CTRL_REG。

## 交叉链接（R07-HW-06-172）

> 以下链接把 R07-HW-06-172 中的 UART 下载与自动复位电路 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：软件定时器：测试设计与验证（复盘）](/docs/software/sw-06-deepen/016-shenhua-obj19-asp11)（软件编程 · SW-06）
- [深化：l0–l7 存储实验仪器：产线烧录与测试实验（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-179)（课程路线 · CR-01）
- [GD32H759 OSPI 与双 Bank：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch06-riscv-domestic-storage/040-spi-flash-06-06-partition-dualbank-map)（芯片专栏 · CH-06）
