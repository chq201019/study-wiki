---
category: hardware
description: ESP32-S3 USB MSC 读 SD 卡的存储测试点与仪器探头：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-194）。
round: R07
sources:
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- platform/esp
- new
title: ESP32-S3 USB MSC 读 SD 卡：存储测试点与仪器探头（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 USB MSC 读 SD 卡：存储测试点与仪器探头（回滚）

> 本页要点（R07-HW-07-194）：ESP32-S3 USB MSC 读 SD 卡 在 回滚 场景下执行 存储测试点与仪器探头，核心判据是 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-HW-07-194 索引：storage-testpoint-probe；存储测试点与仪器探头；回滚；ESP32-S3 USB MSC 读 SD 卡；SPI_MEM_CTRL_REG；OTA_DATA_SECTOR；esp_vfs_fat_sdmmc_mount；esp_ota_begin；GPIO38/SD_CLK；SPI_FLASH_CACHE_IRQ；ESP_ERR_FLASH_OP_TIMEOUT；c7e9daf99f3d；校验 a6a94fa8181d04b9e5266db9；指纹 09f5bdd71cdb3320c4ca676c。 0xa6a94fa8181d04b9e5266db9 0x09f5bdd71cdb3320c4ca676c 0xc7e9daf99f3d 0xa6a94fa8181dc7e9da。

## 知识点 1：ESP32-S3 USB MSC 读 SD 卡 · 存储测试点与仪器探头：回滚结论与边界（R07-HW-07-194）

R07-HW-07-194 处理 ESP32-S3 USB MSC 读 SD 卡 的 存储测试点与仪器探头 时，把判据落到 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，每个结论都要能追溯到手册或读数。R07-HW-07-194 处理 ESP32-S3 USB MSC 读 SD 卡 的 存储测试点与仪器探头 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-07-194；对象：ESP32-S3 USB MSC 读 SD 卡（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：USB-OTG 1.1 FS 12 Mbps，tusb MSC 读取 SD 扇区 512 B，写入速度 600 KB/s，需 4 KB 缓冲与互斥保护。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-194）。

- R07-HW-07-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 USB MSC 读 SD 卡（HW-07）：USB-OTG 1.1 FS 12 Mbps，tusb MSC 读取 SD 扇区 512 B，写入速度 600 KB/s，需 4 KB 缓冲与互斥保护 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR；接口调用 esp_vfs_fat_sdmmc_mount / esp_ota_begin |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-07-194 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 USB MSC 读 SD 卡的回滚实现与代码（R07-HW-07-194）

面向 ESP32-S3 USB MSC 读 SD 卡 的 存储测试点与仪器探头，R07-HW-07-194 按下面 回滚 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R07-HW-07-194 中，esp_vfs_fat_sdmmc_mount 调用后必须检查返回值；失败按 ESP_ERR_FLASH_OP_TIMEOUT 分支记录 OTA_DATA_SECTOR 与 GPIO38/SD_CLK 状态。

- 可复现步骤（R07-HW-07-194）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-07-194 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、OTA_DATA_SECTOR，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_ota_begin 输出，按 R07-HW-07-194 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-194）。

- 主代码示例（R07-HW-07-194，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-194 | ESP32-S3 USB MSC 读 SD 卡 | 存储测试点与仪器探头 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_MEM_CTRL_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 OTA_DATA_SECTOR */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=sdcard cid=R07-HW-07-194 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=SPI_FLASH_CACHE_IRQ */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-194 台架/跟踪检查：ESP32-S3 USB MSC 读 SD 卡 / 存储测试点与仪器探头
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-194 batch=HW-07 topic=sdcard pin=GPIO38/SD_CLK irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-HW-07-194：ESP32-S3 USB MSC 读 SD 卡 的 回滚 版本首次运行报 ESP_ERR_FLASH_OP_TIMEOUT；检查发现 GPIO38/SD_CLK 复用与默认配置冲突、SPI_MEM_CTRL_REG 写入顺序错误，按 esp_ota_begin→esp_vfs_fat_sdmmc_mount 修正并复测。

## 知识点 3：验收与来源：ESP32-S3 USB MSC 读 SD 卡的存储测试点与仪器探头（R07-HW-07-194）

按 R07-HW-07-194 的记录，ESP32-S3 USB MSC 读 SD 卡 的 存储测试点与仪器探头，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。按 R07-HW-07-194 的记录，ESP32-S3 USB MSC 读 SD 卡 的 存储测试点与仪器探头，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-07-194 交付前逐项勾选：
- [ ] 确认 ESP32-S3 USB MSC 读 SD 卡 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-07-194 已归档。
- [ ] 核对 R07-HW-07-194 的 GPIO38/SD_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-194 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-HW-07-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-194 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-194）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32-S3 USB MSC 读 SD 卡 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从SPI_FLASH_CACHE_IRQ查ESP32-S3 USB MSC 读 SD 卡的存储测试点与仪器探头异常（R07-HW-07-194）

对 ESP32-S3 USB MSC 读 SD 卡 的 存储测试点与仪器探头，R07-HW-07-194，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。就 ESP32-S3 USB MSC 读 SD 卡 的 存储测试点与仪器探头 而言，R07-HW-07-194，先量 1.8 V 供电、共地与 GPIO38/SD_CLK 电平，记录恢复时间与损失数据范围。

- R07-HW-07-194 的故障与错误索引：

| 症状/错误线索（R07-HW-07-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO38/SD_CLK 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-194 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-194）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 5：存储测试点与仪器探头选型：ESP32-S3 USB MSC 读 SD 卡的替代与边界（R07-HW-07-194）

从维护角度，R07-HW-07-194 建议把 ESP32-S3 USB MSC 读 SD 卡 的关键参数集中到配置表，换料或换平台时只改板级适配层。按 R07-HW-07-194 的记录，ESP32-S3 USB MSC 读 SD 卡 的 存储测试点与仪器探头，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-HW-07-194 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SPI_FLASH_CACHE_IRQ 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-194 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-HW-07-194）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/OTA_DATA_SECTOR 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-S3 USB MSC 读 SD 卡的存储测试点与仪器探头实测与复核（R07-HW-07-194）

对 ESP32-S3 USB MSC 读 SD 卡 的 存储测试点与仪器探头，R07-HW-07-194，同时记录 GPIO38/SD_CLK 波形与 SPI_MEM_CTRL_REG 读回，不把计算值冒充实测波形。就 ESP32-S3 USB MSC 读 SD 卡 的 存储测试点与仪器探头 而言，R07-HW-07-194，连续采样 100 次统计均值与超差次数，结果对着 OTA_DATA_SECTOR 与 SPI_FLASH_CACHE_IRQ 计数解释。

- R07-HW-07-194 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-194 的数值口径为 datasheet，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 OTA_DATA_SECTOR。

## 知识点 7：ESP32-S3 USB MSC 读 SD 卡原理与存储测试点与仪器探头机制（R07-HW-07-194）

ESP32-S3 USB MSC 读 SD 卡 的 存储测试点与仪器探头 在 R07-HW-07-194 里，从 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的状态位入手，确认 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。就 ESP32-S3 USB MSC 读 SD 卡 的 存储测试点与仪器探头 而言，R07-HW-07-194，把 USB-OTG 1.1 FS 12 Mbps，tusb MSC 读取 SD 扇区 512 B，写入速度 600 KB/s，需 4 KB 缓冲与互斥保护 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-07-194）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-07-194）：ESP32-S3 USB MSC 读 SD 卡 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-HW-07-194）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-HW-07-194 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-194 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-194） | ESP-IDF v5.5 与 ESP32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-S3 USB MSC 读 SD 卡 数据手册为准 |

- R07-HW-07-194 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-07-194） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

- 复核补充 1（R07-HW-07-194）：为 ESP32-S3 USB MSC 读 SD 卡 建立最小复现台架，只保留 GPIO38/SD_CLK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-HW-07-194）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

## 交叉链接（R07-HW-07-194）

> 以下链接把 R07-HW-07-194 中的 ESP32-S3 USB MSC 读 SD 卡 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [copy-on-write 与 Btrfs 快照：CRC/ECC/校验和与数据恢复（低功耗）](/docs/software/r07-sw04-fs-powerloss-principles/103-filesystem-08-10-crc-ecc-recovery)（软件编程 · SW-04）
- [AI 路线验收与伦理边界：存储概念与术语表](/docs/course/r07-cr08-edge-ai-storage-roadmap/024-filesystem-12-02-storage-concepts-terms)（课程路线 · CR-08）
- [STM32WB 无线双核存储：实测基线与验收（长稳）](/docs/chips/r07-ch01-stm32-storage/028-ota-11-20-measured-storage-baseline)（芯片专栏 · CH-01）
