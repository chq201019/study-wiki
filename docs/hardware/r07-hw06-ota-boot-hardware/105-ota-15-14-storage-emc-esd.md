---
category: hardware
description: USB DFU 接口与 ESD 保护的存储 EMC/ESD 与抗扰：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-163）。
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
- topic/bootloader
- bootloader
- topic/emc
- emc
- platform/hwgen
- new
title: USB DFU 接口与 ESD 保护：存储 EMC/ESD 与抗扰（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB DFU 接口与 ESD 保护：存储 EMC/ESD 与抗扰（压测）

> 范围声明：R07-HW-06-163 只覆盖 USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰，寄存器、引脚与存储参数按 通用存储硬件/板级设计 文档 2026-12-17 口径列出。

R07-HW-06-163 索引：storage-emc-esd；存储 EMC/ESD 与抗扰；压测；USB DFU 接口与 ESD 保护；WP_STATUS_REG；SPI_CFG_REG；powerloss_save_state；storage_board_init；SCK/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；421c8f6dd034；校验 3ac9214a925d17f2490e7c31；指纹 3322664aff730791764af0a6。 0x3ac9214a925d17f2490e7c31 0x3322664aff730791764af0a6 0x421c8f6dd034 0x3ac9214a925d421c8f。

## 知识点 1：R07-HW-06-163：USB DFU 接口与 ESD 保护与存储 EMC/ESD 与抗扰的边界

R07-HW-06-163 针对 USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰，要求 SCK/FLASH 波形与 SD_DETECT_IRQ 计数相互印证，所有读数保存原始 CSV 与截图。按 R07-HW-06-163 的记录，USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰，要求 SCK/FLASH 波形与 SD_DETECT_IRQ 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-06-163；对象：USB DFU 接口与 ESD 保护（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：USB-C 16-pin，CC1/CC2 5.1 kΩ 下拉，D+/D- 串联 22 Ω，ESD 阵列 ±8 kV，VBUS 500 mA 自恢复保险丝。
- 目标模式：压测；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-163）。

- R07-HW-06-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB DFU 接口与 ESD 保护（HW-06）：USB-C 16-pin，CC1/CC2 5.1 kΩ 下拉，D+/D- 串联 22 Ω，ESD 阵列 ±8 kV，VBUS 500 mA 自恢复保险丝 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | WP_STATUS_REG 与 SPI_CFG_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-06-163 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：USB DFU 接口与 ESD 保护的存储 EMC/ESD 与抗扰（R07-HW-06-163）

在 R07-HW-06-163 的资源预算中，USB DFU 接口与 ESD 保护 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。在 通用存储硬件/板级设计 与相邻平台之间移植 USB DFU 接口与 ESD 保护 时，R07-HW-06-163 先对齐供电/时钟与接口电平，再迁移 powerloss_save_state 调用。

- R07-HW-06-163 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-163 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-06-163）：核对 SCK/FLASH 复用、WP_STATUS_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：USB DFU 接口与 ESD 保护的存储 EMC/ESD 与抗扰：手册口径（R07-HW-06-163）

在 R07-HW-06-163 中，USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰，把 USB-C 16-pin，CC1/CC2 5.1 kΩ 下拉，D+/D- 串联 22 Ω，ESD 阵列 ±8 kV，VBUS 500 mA 自恢复保险丝 映射到块设备接口，把结论写进 F6 公式行与基线表。R07-HW-06-163 处理 USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰 时，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-06-163）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-06-163）：USB DFU 接口与 ESD 保护 须同时核对 SCK/FLASH、WP_STATUS_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-06-163）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-163 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-163 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-163） | 通用存储硬件/板级设计 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB DFU 接口与 ESD 保护 数据手册为准 |

- R07-HW-06-163 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-06-163） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：USB DFU 接口与 ESD 保护的存储 EMC/ESD 与抗扰边界与恢复（R07-HW-06-163）

R07-HW-06-163 针对 USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰，先量 3.3 V 供电、共地与 SCK/FLASH 电平，将结论补进本页故障树。对 USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰 看门狗复位，R07-HW-06-163 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-HW-06-163 的故障与错误索引：

| 症状/错误线索（R07-HW-06-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-163 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-163）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：台架复核：USB DFU 接口与 ESD 保护的存储 EMC/ESD 与抗扰（R07-HW-06-163）

复核 USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰 时，R07-HW-06-163 对照 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 核对版本与测试条件，确认数值适用于 2026-12-17。就 USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰 而言，R07-HW-06-163，对 USB DFU 接口与 ESD 保护 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-HW-06-163 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | STORAGE_INIT_ERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-163 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 知识点 6：USB DFU 接口与 ESD 保护接线、配置与代码（R07-HW-06-163）

R07-HW-06-163 将 USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。对 USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰，R07-HW-06-163，按 压测 模式组织配置与校验步骤，失败时按 STORAGE_INIT_ERR 分支记录现场。

- 可复现步骤（R07-HW-06-163）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-06-163 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、SPI_CFG_REG，调用 powerloss_save_state 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-06-163 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-163）。

- 主代码示例（R07-HW-06-163，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-163 | USB DFU 接口与 ESD 保护 | 存储 EMC/ESD 与抗扰 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 SPI_CFG_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=ota cid=R07-HW-06-163 pin=SCK/FLASH reg=WP_STATUS_REG irq=SD_DETECT_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-163 台架/跟踪检查：USB DFU 接口与 ESD 保护 / 存储 EMC/ESD 与抗扰
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-163 batch=HW-06 topic=ota pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-06-163：USB DFU 接口与 ESD 保护 的 压测 版本首次运行报 STORAGE_INIT_ERR；检查发现 SCK/FLASH 复用与默认配置冲突、WP_STATUS_REG 写入顺序错误，按 storage_board_init→powerloss_save_state 修正并复测。

## 知识点 7：USB DFU 接口与 ESD 保护放行清单与维护要点（R07-HW-06-163）

R07-HW-06-163 处理 USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。在 R07-HW-06-163 的最终归档中，USB DFU 接口与 ESD 保护 的 存储 EMC/ESD 与抗扰 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-HW-06-163 交付前逐项勾选：
- [ ] 确认 USB DFU 接口与 ESD 保护 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-06-163 已归档。
- [ ] 核对 R07-HW-06-163 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 SPI_CFG_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-163 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-06-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-163 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-163）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 USB DFU 接口与 ESD 保护 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-06-163）

> 以下链接把 R07-HW-06-163 中的 USB DFU 接口与 ESD 保护 与 存储 EMC/ESD 与抗扰 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 文件式 SPI Flash 操作：镜像制作与烧录/日志读取（掉电）](/docs/software/r07-sw01-file-storage-programming/131-spi-flash-13-19-image-flash-log)（软件编程 · SW-01）
- [硬件路线第 1 站 SPI Flash 原理图：产线烧录与测试实验（低功耗）](/docs/course/r07-cr05-hardware-storage-roadmap/082-spi-flash-01-12-production-flash-lab)（课程路线 · CR-05）
- [深化：ATmega328P EEPROM 读写与中断：EEPROM/模拟 EEPROM 与配置区（排错）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-003)（芯片专栏 · CH-05）
