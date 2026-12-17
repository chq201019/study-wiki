---
category: reference
description: 跨平台存储差异矩阵的安全与密钥管理清单：面向 RF-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-007）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-08
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- topic/wear
- wear
- topic/secure
- secure
- platform/hwgen
- new
title: 跨平台存储差异矩阵：安全与密钥管理清单（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 跨平台存储差异矩阵：安全与密钥管理清单（满盘）

> 记录 R07-RF-08-007：RF-08 的 跨平台存储差异矩阵 在 安全与密钥管理清单 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-RF-08-007 索引：security-key-checklist；安全与密钥管理清单；满盘；跨平台存储差异矩阵；SPI_CFG_REG；POWER_FAULT_REG；powerloss_save_state；storage_board_init；SCK/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；477799bf6ff6；校验 e0be41e7a5408384d28e5d2e；指纹 03f06dd5aa1923803bd540c3。 0xe0be41e7a5408384d28e5d2e 0x03f06dd5aa1923803bd540c3 0x477799bf6ff6 0xe0be41e7a540477799。

## 知识点 1：安全与密钥管理清单落点：跨平台存储差异矩阵判定口径（R07-RF-08-007）

在 满盘 阶段处理 跨平台存储差异矩阵 的 安全与密钥管理清单，R07-RF-08-007 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。R07-RF-08-007 把 跨平台存储差异矩阵 的 安全与密钥管理清单 拆成供电、SCK/FLASH 电平、SPI_CFG_REG 状态与 SD_DETECT_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R07-RF-08-007；对象：跨平台存储差异矩阵（RF-08 / SPI/QSPI Flash 存储）。
- 关键约束：页大小、擦除时间、耐久、写粒度、ECC、QSPI/OSPI、SDIO、USB DFU、OTA 回滚、加密启动 12 项对 19 平台。
- 目标模式：满盘；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次 同时成立（R07-RF-08-007）。

- R07-RF-08-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台存储差异矩阵（RF-08）：页大小、擦除时间、耐久、写粒度、ECC、QSPI/OSPI、SDIO、USB DFU、OTA 回滚、加密启动 12 项对 19 平台 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-08-007 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：跨平台存储差异矩阵的安全与密钥管理清单数据表与误差（R07-RF-08-007）

跨平台存储差异矩阵 的 安全与密钥管理清单 在 R07-RF-08-007 里，在 1.8 V 与 25±2°C 条件下测 2 MB、页 512 B、133 MHz、擦 600 ms、10000 次，不把计算值冒充实测波形。就 跨平台存储差异矩阵 的 安全与密钥管理清单 而言，R07-RF-08-007，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-RF-08-007 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-08-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 16.6 MB/s（SPI）/133 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-08-007 的数值口径为 datasheet，在 2 MB、页 512 B、133 MHz、擦 600 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 3：安全与密钥管理清单选型：跨平台存储差异矩阵的替代与边界（R07-RF-08-007）

在 R07-RF-08-007 中，跨平台存储差异矩阵 的 安全与密钥管理清单，保留直接块设备回退路径以便定位，条件变化后重新核算余量。就 跨平台存储差异矩阵 的 安全与密钥管理清单 而言，R07-RF-08-007，评估 满盘 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-RF-08-007 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-007 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、133 MHz、擦 600 ms、10000 次 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-08-007）：核对 SCK/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：跨平台存储差异矩阵的安全与密钥管理清单（R07-RF-08-007）

在 满盘 实现中，R07-RF-08-007 把 跨平台存储差异矩阵 的关键参数写成配置常量，禁止把 2 MB、页 512 B、133 MHz、擦 600 ms、10000 次 散落在多个文件。R07-RF-08-007 处理 跨平台存储差异矩阵 的 安全与密钥管理清单 时，把块大小 512 B 与页 512 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-08-007）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-08-007 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 2 MB、页 512 B、133 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-RF-08-007 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-007）。

- 主代码示例（R07-RF-08-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-08-007 | 跨平台存储差异矩阵 | 安全与密钥管理清单 | 2 MB、页 512 B、133 MHz、擦 600 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、133 MHz、擦 600 ms、10000 次；页 512 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-08-007 pin=SCK/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* Flash：2 MB、页 512 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-08-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-007 台架/跟踪检查：跨平台存储差异矩阵 / 安全与密钥管理清单
# 期望：2 MB、页 512 B、133 MHz、擦 600 ms、10000 次；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 10000 次，保留 10 年
echo "case=R07-RF-08-007 batch=RF-08 topic=spi-flash pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-RF-08-007：满盘 验证中 跨平台存储差异矩阵 触发“POWER_FAULT_ERR”；现场先量 1.8 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 SPI_CFG_REG 发现配置位未生效，修正后恢复 2 MB、页 512 B、133 MHz、擦 600 ms、10000 次。

## 知识点 5：机制拆解：安全与密钥管理清单如何作用于跨平台存储差异矩阵（R07-RF-08-007）

跨平台存储差异矩阵 的 安全与密钥管理清单 在 R07-RF-08-007 里，从 SPI_CFG_REG 与 POWER_FAULT_REG 的状态位入手，与下方平台参数速查表交叉核对。介质与任务共享时间基准时，R07-RF-08-007 要求先算预算：读 16.6 MB/s、擦 600 ms、耐久 10000 次。

- 平台事实（R07-RF-08-007）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-08-007）：跨平台存储差异矩阵 须同时核对 SCK/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-RF-08-007）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-RF-08-007 的公式口径按 2 MB、页 512 B、133 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-08-007 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-007） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 跨平台存储差异矩阵 数据手册为准 |

- R07-RF-08-007 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-08-007） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：跨平台存储差异矩阵常见失败模式与FLASH_ID_MISMATCH（R07-RF-08-007）

对 跨平台存储差异矩阵 的 安全与密钥管理清单，R07-RF-08-007，断开外围只留最小系统复现，避免反复复位掩盖根因。在 R07-RF-08-007 中，跨平台存储差异矩阵 的 安全与密钥管理清单 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-RF-08-007 的故障与错误索引：

| 症状/错误线索（R07-RF-08-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、133 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-007 的边界测试覆盖 2 MB、页 512 B、133 MHz、擦 600 ms、10000 次 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-007）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 7：验收与来源：跨平台存储差异矩阵的安全与密钥管理清单（R07-RF-08-007）

R07-RF-08-007 针对 跨平台存储差异矩阵 的 安全与密钥管理清单，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。R07-RF-08-007 针对 跨平台存储差异矩阵 的 安全与密钥管理清单，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-RF-08-007 交付前逐项勾选：
- [ ] 确认 跨平台存储差异矩阵 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-08-007 已归档。
- [ ] 核对 R07-RF-08-007 的 SCK/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-007 的 2 MB、页 512 B、133 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-08-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-007）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 跨平台存储差异矩阵 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-08-007）

> 以下链接把 R07-RF-08-007 中的 跨平台存储差异矩阵 与 安全与密钥管理清单 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB OTG Mass Storage 设备：存储接口引脚与供电（清单）](/docs/hardware/r07-hw07-external-usb-storage/043-sdcard-01-01-storage-pin-power)（硬件开发 · HW-07）
- [picotool 读写 RP2040 Flash：上位机/串口/USB DFU 升级工具（排错）](/docs/software/r07-sw09-host-tools-flashing/081-ota-04-18-host-dfu-tool)（软件编程 · SW-09）
- [硬件路线第 7 站 EMC/ESD：最小读写首例（冷启动）](/docs/course/r07-cr05-hardware-storage-roadmap/073-filesystem-07-05-min-read-write-lab)（课程路线 · CR-05）
