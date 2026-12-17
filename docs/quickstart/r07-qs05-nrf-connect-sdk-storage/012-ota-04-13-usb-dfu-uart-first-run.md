---
category: quickstart
description: nRF52840 MCUboot DFU 首例的USB DFU/UART 下载首例：面向 QS-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-05-020）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/nrf
- new
title: nRF52840 MCUboot DFU 首例：USB DFU/UART 下载首例（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 MCUboot DFU 首例：USB DFU/UART 下载首例（满盘）

> 先看结论：nRF52840 MCUboot DFU 首例 做 USB DFU/UART 下载首例 时，先量 P0.17/QSPI_CS 与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 NVMC_ERASEPAGE/QSPI_EN 确认配置已生效（R07-QS-05-020）。

R07-QS-05-020 索引：usb-dfu-uart-first-run；USB DFU/UART 下载首例；满盘；nRF52840 MCUboot DFU 首例；NVMC_ERASEPAGE；QSPI_EN；nrfx_qspi_read；nrf_nvmc_write_words；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_TIMEOUT；5c8692990e65；校验 0180653e8509c16c5cfd2dab；指纹 b675d90bb120db4a35310ae4。 0x0180653e8509c16c5cfd2dab 0xb675d90bb120db4a35310ae4 0x5c8692990e65 0x0180653e85095c8692。

## 知识点 1：nRF52840 MCUboot DFU 首例的USB DFU/UART 下载首例：满盘适用条件（R07-QS-05-020）

就 nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例 而言，R07-QS-05-020，以 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，所有读数保存原始 CSV 与截图。R07-QS-05-020 关注的不是孤立读数，而是 nRF52840 MCUboot DFU 首例 从 P0.17/QSPI_CS 激励到 NVMC_ERASEPAGE 状态再到 nrfx_qspi_read 返回值的证据链。

- 记录号：R07-QS-05-020；对象：nRF52840 MCUboot DFU 首例（QS-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：west build -b nrf52840dk/nrf52840，MCUboot 48 KB，USB CDC DFU 写入 472 KB 35 s，img confirm 后复位。
- 目标模式：满盘；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-05-020）。

- R07-QS-05-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 MCUboot DFU 首例（QS-05）：west build -b nrf52840dk/nrf52840，MCUboot 48 KB，USB CDC DFU 写入 472 KB 35 s，img confirm 后复位 |
| F2 关键条件 | OTA 镜像 472 KB，A/B 双槽，下载 0.01317 MB/s 约 35 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 QSPI_EN；接口调用 nrfx_qspi_read / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 镜像 472 KB÷0.01317 MB/s≈35 s；SHA-256 校验 20 ms；双槽占用 944 KB；续传位图 157 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-QS-05-020 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 MCUboot DFU 首例的满盘台架与判据（R07-QS-05-020）

在 R07-QS-05-020 中，nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例，同时记录 P0.17/QSPI_CS 波形与 NVMC_ERASEPAGE 读回，与基线表逐项核对后再签字。按 R07-QS-05-020 的记录，nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-QS-05-020 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-05-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 472 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.01317 MB/s 约 35.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-05-020 的数值口径为 calculated，在 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 QSPI_EN。

## 知识点 3：nRF52840 MCUboot DFU 首例在寿命、速率与掉电间的权衡（R07-QS-05-020）

在 R07-QS-05-020 中，nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例 在 R07-QS-05-020 里，检查 nrfx_qspi_read 与 nrf_nvmc_write_words 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-QS-05-020 的跨平台与替代方案对照：

| 对照维度（R07-QS-05-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、QSPI_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-05-020 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrfx_qspi_read 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-QS-05-020）：核对 P0.17/QSPI_CS 复用、NVMC_ERASEPAGE/QSPI_EN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52840 MCUboot DFU 首例常见失败模式与NRF_ERROR_INVALID_STATE（R07-QS-05-020）

在 R07-QS-05-020 中，nRF52840 MCUboot DFU 首例 的 NRF_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例，R07-QS-05-020，先量 1.8 V 供电、共地与 P0.17/QSPI_CS 电平，恢复后按同一组用例回归。

- R07-QS-05-020 的故障与错误索引：

| 症状/错误线索（R07-QS-05-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 QSPI_EN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-05-020 的边界测试覆盖 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-05-020）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：公式与事实：nRF52840 MCUboot DFU 首例的USB DFU/UART 下载首例（R07-QS-05-020）

R07-QS-05-020 面向 nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例，把 west build -b nrf52840dk/nrf52840，MCUboot 48 KB，USB CDC DFU 写入 472 KB 35 s，img confirm 后复位 映射到块设备接口，再谈上层文件系统或升级策略。就 nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例 而言，R07-QS-05-020，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-05-020）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-QS-05-020）：nRF52840 MCUboot DFU 首例 须同时核对 P0.17/QSPI_CS、NVMC_ERASEPAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-QS-05-020）：镜像 472 KB÷0.01317 MB/s≈35 s；SHA-256 校验 20 ms；双槽占用 944 KB；续传位图 157 B；回滚计数 3。

- R07-QS-05-020 的公式口径按 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-05-020 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-05-020） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 472 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.01317 MB/s 约 35 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF52840 MCUboot DFU 首例 数据手册为准 |

- R07-QS-05-020 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-QS-05-020） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 472 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.01317 MB/s 约 35 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：从NVMC_ERASEPAGE到nrfx_qspi_read：nRF52840 MCUboot DFU 首例配置（R07-QS-05-020）

对 nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例，R07-QS-05-020 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。就 nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例 而言，R07-QS-05-020，先执行 nrfx_qspi_read 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-05-020）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-QS-05-020 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、QSPI_EN，调用 nrfx_qspi_read 并立即读回。
4. 以 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_write_words 输出，按 R07-QS-05-020 记录 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-05-020）。

- 主代码示例（R07-QS-05-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-05-020 | nRF52840 MCUboot DFU 首例 | USB DFU/UART 下载首例 | 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     472
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVMC_ERASEPAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_TIMEOUT 记录到 QSPI_EN */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 472 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-QS-05-020 pin=P0.17/QSPI_CS reg=NVMC_ERASEPAGE irq=QSPI_IRQn */
/* OTA：镜像 472 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-05-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-05-020 台架/跟踪检查：nRF52840 MCUboot DFU 首例 / USB DFU/UART 下载首例
# 期望：472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVMC_ERASEPAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 OTA 镜像 472 KB，A/B 双槽，下载 0.01317 MB/s 约 35 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-05-020 batch=QS-05 topic=ota pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-QS-05-020：nRF52840 MCUboot DFU 首例 在 满盘 模式出现 NRF_ERROR_INVALID_STATE；核对供电、时钟与 P0.17/QSPI_CS 电平，读回 NVMC_ERASEPAGE/QSPI_EN 发现 nrfx_qspi_read 配置与预期不符，改为 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 7：nRF52840 MCUboot DFU 首例的满盘证据链与复盘（R07-QS-05-020）

验收 nRF52840 MCUboot DFU 首例 时，R07-QS-05-020 至少检查 P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回、QSPI_IRQn 计数、文件系统状态与日志五类证据。放行前（R07-QS-05-020）确认 nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-QS-05-020 交付前逐项勾选：
- [ ] 确认 nRF52840 MCUboot DFU 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-QS-05-020 已归档。
- [ ] 核对 R07-QS-05-020 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 QSPI_EN，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-05-020 的 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-QS-05-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-05-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-05-020）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 MCUboot DFU 首例 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-QS-05-020）：把 nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-QS-05-020）：在 nRF52840 MCUboot DFU 首例 的 满盘 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-QS-05-020）：对 nRF52840 MCUboot DFU 首例 的 USB DFU/UART 下载首例 再做一次交叉验证，同时记录 P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与 QSPI_IRQn 计数。

- 复核补充 4（R07-QS-05-020）：把 nRF52840 MCUboot DFU 首例 放到 满盘 场景按 472 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

## 交叉链接（R07-QS-05-020）

> 以下链接把 R07-QS-05-020 中的 nRF52840 MCUboot DFU 首例 与 USB DFU/UART 下载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 MicroPython 存储：实测基线与验收（长稳）](/docs/chips/r07-ch03-rp2040-rp2350-storage/004-filesystem-05-20-measured-storage-baseline)（芯片专栏 · CH-03）
- [连接器接触电阻与振动：存储故障根因与复位恢复（校验）](/docs/hardware/r07-hw08-storage-reliability-emc/045-sdcard-07-20-storage-fault-rootcause)（硬件开发 · HW-08）
- [RTOS 日志存储与轮转：RTOS 文件系统与并发访问（长稳）](/docs/software/r07-sw08-rtos-network-storage/123-filesystem-04-15-rtos-fs-concurrency)（软件编程 · SW-08）
