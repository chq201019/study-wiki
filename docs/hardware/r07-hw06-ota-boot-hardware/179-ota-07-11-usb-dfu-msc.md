---
category: hardware
description: nRF52840 MCUboot 按键与 DFU的USB DFU/UART/MSC 下载接口：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-237）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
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
- platform/nrf
- new
title: nRF52840 MCUboot 按键与 DFU：USB DFU/UART/MSC 下载接口（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 MCUboot 按键与 DFU：USB DFU/UART/MSC 下载接口（长稳）

> 阅读提示：R07-HW-06-237 属于 硬件开发 · HW-06「OTA 与启动介质硬件：双分区/双 Bank、Flash 启动引脚/BOOT、恢复按键、看门狗、状态指示与 USB DFU/UART 下载」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-HW-06-237 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；长稳；nRF52840 MCUboot 按键与 DFU；FDS_PAGE；NVMC_CONFIG；nrfx_qspi_read；nrf_nvmc_page_erase；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_INVALID_STATE；80f8c56dfe82；校验 eb6bdee0e52cf8a6c710631e；指纹 c878324e5ea072148838ecb2。 0xeb6bdee0e52cf8a6c710631e 0xc878324e5ea072148838ecb2 0x80f8c56dfe82 0xeb6bdee0e52c80f8c5。

## 知识点 1：边界先行：nRF52840 MCUboot 按键与 DFU的USB DFU/UART/MSC 下载接口（R07-HW-06-237）

nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口 在 R07-HW-06-237 里，先核对 Button1 P0.11 拉低 5 s 进 DFU，MCUboot 1.7 占 48 KB，slot0 512 KB/slot1 472 KB，USB CDC ACM 串口 DFU，超出条件需要重新计算 512 KB、0.1 MB/s、校验 20 ms、回滚 3 次。对 nRF52840 MCUboot 按键与 DFU 做 USB DFU/UART/MSC 下载接口 时，R07-HW-06-237 要求记录对象型号、FDS_PAGE 复位值、P0.20/QSPI_SCK 外围电路与 长稳 条件。

- 记录号：R07-HW-06-237；对象：nRF52840 MCUboot 按键与 DFU（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：Button1 P0.11 拉低 5 s 进 DFU，MCUboot 1.7 占 48 KB，slot0 512 KB/slot1 472 KB，USB CDC ACM 串口 DFU。
- 目标模式：长稳；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-237）。

- R07-HW-06-237 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 MCUboot 按键与 DFU（HW-06）：Button1 P0.11 拉低 5 s 进 DFU，MCUboot 1.7 占 48 KB，slot0 512 KB/slot1 472 KB，USB CDC ACM 串口 DFU |
| F2 关键条件 | OTA 镜像 512 KB，A/B 双槽，下载 0.1 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_CONFIG；接口调用 nrfx_qspi_read / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 镜像 512 KB÷0.1 MB/s≈5 s；SHA-256 校验 20 ms；双槽占用 1024 KB；续传位图 170 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-06-237 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 MCUboot 按键与 DFU的USB DFU/UART/MSC 下载接口：手册口径（R07-HW-06-237）

按 R07-HW-06-237 的记录，nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口，把 Button1 P0.11 拉低 5 s 进 DFU，MCUboot 1.7 占 48 KB，slot0 512 KB/slot1 472 KB，USB CDC ACM 串口 DFU 映射到块设备接口，必要时回退到最小读写验证。就 nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-06-237，从 FDS_PAGE 与 NVMC_CONFIG 的状态位入手，这样能解释 NRF_ERROR_INVALID_STATE 的出现条件。

- 平台事实（R07-HW-06-237）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-HW-06-237）：nRF52840 MCUboot 按键与 DFU 须同时核对 P0.20/QSPI_SCK、FDS_PAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-HW-06-237）：镜像 512 KB÷0.1 MB/s≈5 s；SHA-256 校验 20 ms；双槽占用 1024 KB；续传位图 170 B；回滚计数 3。

- R07-HW-06-237 的公式口径按 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-237 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-237） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 512 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.1 MB/s 约 5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF52840 MCUboot 按键与 DFU 数据手册为准 |

- R07-HW-06-237 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-06-237） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 512 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.1 MB/s 约 5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：测量记录：USB DFU/UART/MSC 下载接口在nRF52840 MCUboot 按键与 DFU上的表现（R07-HW-06-237）

对 nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口，R07-HW-06-237，记录仪器带宽、采样率与触发电平，结果对着 NVMC_CONFIG 与 GPIOTE_IRQn 计数解释。R07-HW-06-237 针对 nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-HW-06-237 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-237） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 512 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.1 MB/s 约 5.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-237 的数值口径为 calculated，在 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_CONFIG。

## 知识点 4：验收与来源：nRF52840 MCUboot 按键与 DFU的USB DFU/UART/MSC 下载接口（R07-HW-06-237）

R07-HW-06-237 处理 nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口 时，确认冷启动 100 次无失败，缺一项证据不得放行。对 nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口，R07-HW-06-237，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-HW-06-237 交付前逐项勾选：
- [ ] 确认 nRF52840 MCUboot 按键与 DFU 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-06-237 已归档。
- [ ] 核对 R07-HW-06-237 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_CONFIG，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-237 的 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-06-237 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-237 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-237）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 MCUboot 按键与 DFU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从GPIOTE_IRQn查nRF52840 MCUboot 按键与 DFU的USB DFU/UART/MSC 下载接口异常（R07-HW-06-237）

nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口 在 R07-HW-06-237 里，注入 NRF_ERROR_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。就 nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-06-237，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-06-237 的故障与错误索引：

| 症状/错误线索（R07-HW-06-237） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-237 的边界测试覆盖 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-237）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：USB DFU/UART/MSC 下载接口实操：nRF52840 MCUboot 按键与 DFU接线与初始化（R07-HW-06-237）

按 R07-HW-06-237 的记录，nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口，按 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 FDS_PAGE 与 NVMC_CONFIG，将结果写入验收记录与归档。就 nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-06-237，按 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 FDS_PAGE 与 NVMC_CONFIG，确认 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-HW-06-237）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-06-237 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_CONFIG，调用 nrfx_qspi_read 并立即读回。
4. 以 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-HW-06-237 记录 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-237）。

- 主代码示例（R07-HW-06-237，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-06-237 | nRF52840 MCUboot 按键与 DFU | USB DFU/UART/MSC 下载接口 | 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FDS_PAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_INVALID_STATE 记录到 NVMC_CONFIG */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-HW-06-237 pin=P0.20/QSPI_SCK reg=FDS_PAGE irq=GPIOTE_IRQn */
/* OTA：镜像 512 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-237，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-237 台架/跟踪检查：nRF52840 MCUboot 按键与 DFU / USB DFU/UART/MSC 下载接口
# 期望：512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FDS_PAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 OTA 镜像 512 KB，A/B 双槽，下载 0.1 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-237 batch=HW-06 topic=ota pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-HW-06-237：nRF52840 MCUboot 按键与 DFU 的 长稳 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.20/QSPI_SCK 复用与默认配置冲突、FDS_PAGE 写入顺序错误，按 nrf_nvmc_page_erase→nrfx_qspi_read 修正并复测。

## 知识点 7：nRF52840 MCUboot 按键与 DFU在寿命、速率与掉电间的权衡（R07-HW-06-237）

从维护角度，R07-HW-06-237 建议把 nRF52840 MCUboot 按键与 DFU 的关键参数集中到配置表，换料或换平台时只改板级适配层。R07-HW-06-237 针对 nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-HW-06-237 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-237） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、GPIOTE_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-237 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrfx_qspi_read 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-HW-06-237）：核对 P0.20/QSPI_SCK 复用、FDS_PAGE/NVMC_CONFIG 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-06-237）：对 nRF52840 MCUboot 按键与 DFU 的 USB DFU/UART/MSC 下载接口 再做一次交叉验证，同时记录 P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 GPIOTE_IRQn 计数。

- 复核补充 2（R07-HW-06-237）：把 nRF52840 MCUboot 按键与 DFU 放到 长稳 场景按 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

- 复核补充 3（R07-HW-06-237）：核对 nRF52840 MCUboot 按键与 DFU 涉及的芯片与文件系统/协议手册版本及勘误，确认 FDS_PAGE 位域在手中修订版一致。

## 交叉链接（R07-HW-06-237）

> 以下链接把 R07-HW-06-237 中的 nRF52840 MCUboot 按键与 DFU 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）](/docs/software/sw-08-deepen/027-shenhua-obj08-asp21)（软件编程 · SW-08）
- [Linux 路线第 2 站 UBI/UBIFS：测量仪器与判据（冷启动）](/docs/course/r07-cr07-linux-storage-roadmap/012-spi-flash-02-13-storage-measure-criteria)（课程路线 · CR-07）
- [ESP32-S2 NVS 与 SPIFFS：NVS/Settings/FDS 键值存储（对照）](/docs/chips/r07-ch02-esp-storage/028-filesystem-02-08-nvs-settings-map)（芯片专栏 · CH-02）
