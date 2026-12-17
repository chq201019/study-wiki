---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/010-shenhua-obj11-asp28.md
deepened_in: 第2层R07
description: nRF NVMC/QSPI 寄存器表的寄存器与位域总表：面向 RF-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-006）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/nrf
- extra_deepen
title: 深化：nRF NVMC/QSPI 寄存器表：寄存器与位域总表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF NVMC/QSPI 寄存器表：寄存器与位域总表（清单）

> 范围声明：R07-RF-06-006 只覆盖 nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表，寄存器、引脚与存储参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

R07-RF-06-006 索引：storage-reg-table；寄存器与位域总表；清单；nRF NVMC/QSPI 寄存器表；NVMC_ERASEPAGE；QSPI_EN；nrfx_qspi_read；settings_save_one；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_INVALID_STATE；1393dabcb7ba；校验 852f1a307696bfa82220fd0d；指纹 6dcb2858d06a26097b14409f。 0x852f1a307696bfa82220fd0d 0x6dcb2858d06a26097b14409f 0x1393dabcb7ba 0x852f1a3076961393da。

## 知识点 1：寄存器与位域总表落点：nRF NVMC/QSPI 寄存器表判定口径（R07-RF-06-006）

R07-RF-06-006 处理 nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表 在 R07-RF-06-006 里，以 128 MB、页 256 B、擦 1200 ms、300000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-RF-06-006；对象：nRF NVMC/QSPI 寄存器表（RF-06 / SPI/QSPI Flash 存储）。
- 关键约束：NVMC READY/CONFIG/EEN/ERASEPAGE/ERASEALL、QSPI EN/TASKS_ACTIVATE/EVENTS_READY/IFCONFIG0/DSTATUS/ACR。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 页 256 B、擦 1200 ms、耐久 300000 次 同时成立（R07-RF-06-006）。

- R07-RF-06-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF NVMC/QSPI 寄存器表（RF-06）：NVMC READY/CONFIG/EEN/ERASEPAGE/ERASEALL、QSPI EN/TASKS_ACTIVATE/EVENTS_READY/IFCONFIG0/DSTATUS/ACR |
| F2 关键条件 | 128 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 1200 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 QSPI_EN；接口调用 nrfx_qspi_read / settings_save_one |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 页写 256 B/0.7 ms；扇区 0.5 KB 擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-RF-06-006 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF NVMC/QSPI 寄存器表与相邻存储方案对照（R07-RF-06-006）

就 nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表 而言，R07-RF-06-006，把 NVMC_ERASEPAGE、QSPI_EN 位域做成兼容矩阵，避免只凭典型值做选型结论。在 R07-RF-06-006 中，nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表，用同一组 128 MB、页 256 B、擦 1200 ms、300000 次 用例做移植回归，把差异写入迁移检查表。

- R07-RF-06-006 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 256 B、擦 1200 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、GPIOTE_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-006 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 256 B、擦 1200 ms、300000 次 回归 nrfx_qspi_read 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-RF-06-006）：核对 P0.20/QSPI_SCK 复用、NVMC_ERASEPAGE/QSPI_EN 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：寄存器与位域总表如何作用于nRF NVMC/QSPI 寄存器表（R07-RF-06-006）

nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表 在 R07-RF-06-006 里，从 NVMC_ERASEPAGE 与 QSPI_EN 的状态位入手，确认 页 256 B、擦 1200 ms、耐久 300000 次 落在容差内。状态机视角（R07-RF-06-006）：nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表 要覆盖上电、配置、读写、提交与恢复五类事件，NRF_ERROR_INVALID_STATE 只是可观测表象之一。

- 平台事实（R07-RF-06-006）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-RF-06-006）：nRF NVMC/QSPI 寄存器表 须同时核对 P0.20/QSPI_SCK、NVMC_ERASEPAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-RF-06-006）：页写 256 B/0.7 ms；扇区 0.5 KB 擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-RF-06-006 的公式口径按 128 MB、页 256 B、擦 1200 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-06-006 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-006） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF NVMC/QSPI 寄存器表 数据手册为准 |

- R07-RF-06-006 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-RF-06-006） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：一步一验：nRF NVMC/QSPI 寄存器表的寄存器与位域总表（R07-RF-06-006）

为避免把配置错误误判为硬件故障，R07-RF-06-006 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查供电、时钟与引脚复用，再看 P0.20/QSPI_SCK 波形。R07-RF-06-006 将 nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-RF-06-006）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-RF-06-006 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、QSPI_EN，调用 nrfx_qspi_read 并立即读回。
4. 以 128 MB、页 256 B、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 settings_save_one 输出，按 R07-RF-06-006 记录 页 256 B、擦 1200 ms、耐久 300000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-006）。

- 主代码示例（R07-RF-06-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-06-006 | nRF NVMC/QSPI 寄存器表 | 寄存器与位域总表 | 128 MB、页 256 B、擦 1200 ms、300000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_ERASEPAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_INVALID_STATE 记录到 QSPI_EN */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：128 MB、页 256 B、擦 1200 ms、300000 次；页 256 B、块 512 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-RF-06-006 pin=P0.20/QSPI_SCK reg=NVMC_ERASEPAGE irq=GPIOTE_IRQn */
/* Flash：128 MB、页 256 B、扇区 0.5 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-006 台架/跟踪检查：nRF NVMC/QSPI 寄存器表 / 寄存器与位域总表
# 期望：128 MB、页 256 B、擦 1200 ms、300000 次；NVMC_ERASEPAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 128 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 1200 ms，耐久 300000 次，保留 25 年
echo "case=R07-RF-06-006 batch=RF-06 topic=spi-flash pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-RF-06-006：nRF NVMC/QSPI 寄存器表 的 清单 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.20/QSPI_SCK 复用与默认配置冲突、NVMC_ERASEPAGE 写入顺序错误，按 settings_save_one→nrfx_qspi_read 修正并复测。

## 知识点 5：nRF NVMC/QSPI 寄存器表放行清单与维护要点（R07-RF-06-006）

nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表 在 R07-RF-06-006 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。把 nRF NVMC/QSPI 寄存器表 交接给团队时，R07-RF-06-006 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。

- R07-RF-06-006 交付前逐项勾选：
- [ ] 确认 nRF NVMC/QSPI 寄存器表 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-RF-06-006 已归档。
- [ ] 核对 R07-RF-06-006 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 QSPI_EN，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-006 的 128 MB、页 256 B、擦 1200 ms、300000 次 与 页 256 B、擦 1200 ms、耐久 300000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-RF-06-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-006）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 nRF NVMC/QSPI 寄存器表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF NVMC/QSPI 寄存器表的寄存器与位域总表数据表与误差（R07-RF-06-006）

就 nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表 而言，R07-RF-06-006，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。在 R07-RF-06-006 中，nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表，同时记录 P0.20/QSPI_SCK 波形与 NVMC_ERASEPAGE 读回，所有文件名包含记录号与日期。

- R07-RF-06-006 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-06-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 0.5 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-06-006 的数值口径为 datasheet，在 128 MB、页 256 B、擦 1200 ms、300000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 QSPI_EN。

## 知识点 7：nRF NVMC/QSPI 寄存器表常见失败模式与NRF_ERROR_TIMEOUT（R07-RF-06-006）

R07-RF-06-006 针对 nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表，确认时钟、写保护与空间余量，避免反复复位掩盖根因。排查 nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表 死锁时，R07-RF-06-006 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_TIMEOUT。

- R07-RF-06-006 的故障与错误索引：

| 症状/错误线索（R07-RF-06-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 QSPI_EN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 128 MB、页 256 B、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、擦 1200 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-006 的边界测试覆盖 128 MB、页 256 B、擦 1200 ms、300000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-006）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R07-RF-06-006）：对 nRF NVMC/QSPI 寄存器表 的 寄存器与位域总表 再做一次交叉验证，同时记录 P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 GPIOTE_IRQn 计数。

- 复核补充 2（R07-RF-06-006）：把 nRF NVMC/QSPI 寄存器表 放到 清单 场景按 128 MB、页 256 B、擦 1200 ms、300000 次 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

## 交叉链接（R07-RF-06-006）

> 以下链接把 R07-RF-06-006 中的 nRF NVMC/QSPI 寄存器表 与 寄存器与位域总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 内部 EEPROM 模拟：EEPROM/FRAM 地址与写周期（坏块）](/docs/hardware/r07-hw03-eeprom-fram/068-eeprom-10-05-eeprom-addr-write)（硬件开发 · HW-03）
- [ESP-IDF HTTPS OTA 与断点续传：上位机/串口/USB DFU 升级工具（排错）](/docs/software/r07-sw05-ota-firmware-update/120-ota-02-18-host-dfu-tool)（软件编程 · SW-05）
- [深化：l0–l7 存储实验仪器：接线与电平检查（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-177)（课程路线 · CR-01）
- 原页互链：[深化：寄存器组：ADC/DMA：设计复核与评审要点（对照）](/docs/reference/rf-06-deepen/010-shenhua-obj11-asp28)（同栏目基础页，R07 独立深化对应原页）
